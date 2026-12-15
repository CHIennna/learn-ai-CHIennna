from __future__ import annotations
import skills
from skills import Skill
from effects import Effect
import random
from typing import Union

class Pokemon:
    name: str = "Pokemon"
    type: str = "Normal"

    def __init__(self, hp: int, attack: int, defense: int, dodge_rate: float = 0.0) -> None:
        # 初始化 Pokemon 的属性
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.defense = defense
        self.dodge_rate = dodge_rate
        self.skills: list[Skill] = self.initialize_skills()
        self.alive = True
        self.statuses: list[Effect] = []
        self.can_move = True # 处理麻痹状态
        self.counterattacking = False # 限制连续反击
        self.shield_rate = 0.0 # 护盾减伤比例
        self.charging_skill : Union[Skill,None] = None # 蓄力技能

    def initialize_skills(self) -> list[Skill]:
        # 抽象方法，子类应实现具体技能初始化
        raise NotImplementedError

    def dodge(self, extra_rate: float = 0.0) -> bool:
        return random.random() < min(1.0, self.dodge_rate+extra_rate)

    def after_dodge(self, opponent: Pokemon) -> None:
        pass

    def use_skill(self, skill: Skill, opponent: Pokemon) -> None:
        if not opponent.alive or not self.alive:
            return
        if not self.can_move:
            print(f"{self.name} is paralyzed and cannot move!")
            self.can_move = True
            return
        if not self.counterattacking and self.charging_skill is not None:
            skill = self.charging_skill
        print(f"{self.name} uses {skill.name}")
        skill.execute(self, opponent)

    def heal_self(self, amount) -> None:
        # 为自身恢复生命值
        if not isinstance(amount, int):
            amount = int(amount)

        self.hp += amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp
        print(f"{self.name} heals {amount} HP! Current HP: {self.hp}/{self.max_hp}")

    # 造成伤害的接口，返回是否命中和实际伤害
    def deal_damage(self, opponent: Pokemon, damage: int, extra_dodge: float = 0.0) -> tuple[bool, int]:
        if not opponent.alive or not self.alive:
            return False, 0
        if opponent.dodge(extra_dodge):
            print(f"{opponent.name} dodged the attack!")
            if not self.counterattacking:
                opponent.after_dodge(self)
            return False, 0
        damage = int(damage * self.type_effectiveness(opponent))
        pre_hp = opponent.hp
        opponent.receive_damage(damage)
        return True, pre_hp - opponent.hp

    def receive_damage(self, damage: int) -> None:
        # 计算伤害并减去防御力，更新 HP
        damage -= self.defense
        if self.shield_rate > 0:
            damage = int(damage * (1 - self.shield_rate))
        if damage <= 0:
            print(f"{self.name}'s defense absorbed the attack!")
            return

        #self.hp -= damage 默认的逻辑可能把hp弄成负数，注释了
        self.hp = max(0, self.hp - damage)
        print(
            f"{self.name} received {damage} damage! Remaining HP: {self.hp}/{self.max_hp}"
        )
        if self.hp <= 0:
            self.alive = False
            print(f"{self.name} has fainted!")
    
    # 添加持续伤害接口，以免被防御力直接抵消
    def receive_status_damage(self, damage: int) -> None:
        if not self.alive:
            return

        self.hp = max(0, self.hp - damage)

        print(f"{self.name} HP: {self.hp}/{self.max_hp}")

        if self.hp <= 0:
            self.alive = False
            print(f"{self.name} has fainted!")

    def add_status_effect(self, effect: Effect) -> None:
        # 添加状态效果
        self.statuses.append(effect)

    def apply_status_effect(self):
        # 应用所有当前的状态效果，并移除持续时间结束的效果
        for status in self.statuses[:]:  # 使用切片防止列表在遍历时被修改
            status.apply(self)
            status.decrease_duration()
            if status.duration <= 0:
                print(f"{self.name}'s {status.name} effect has worn off.")
                self.statuses.remove(status)

    def type_effectiveness(self, opponent: Pokemon) -> float:
        # 计算属性克制的抽象方法，具体实现由子类提供
        raise NotImplementedError

    def begin(self) -> None:
        # 新回合开始时触发的方法
        pass

    def end(self) -> None:
        # 回合结束时触发的方法
        self.shield_rate = 0.0

    def __str__(self) -> str:
        return f"{self.name} type: {self.type}"


# GrassPokemon 类
class GrassPokemon(Pokemon):
    type = "Grass"

    def type_effectiveness(self, opponent: Pokemon) -> float:
        # 针对敌方 Pokemon 的类型，调整效果倍率
        effectiveness = 1.0
        opponent_type = opponent.type

        if opponent_type == "Water" or opponent_type == "Electric":
            effectiveness = 2.0
        elif opponent_type == "Fire":
            effectiveness = 0.5
        return effectiveness

    def begin(self) -> None:
        # 每个回合开始时执行草属性特性
        self.grass_attribute()

    def grass_attribute(self) -> None:
        # 草属性特性：每回合恢复最大 HP 的 10%
        amount = self.max_hp * 0.1
        # 原来给出的这部分和基类的heal_self重复了，那就注释掉了，调用基类的heal就行
        # self.hp += amount
        # if self.hp > self.max_hp:
        #     self.hp = self.max_hp
        # print(
        #     f"{self.name} heals {amount} HP at the start of the turn! Current HP: {self.hp}/{self.max_hp}"
        # )
        self.heal_self(amount)


# Bulbasaur 妙蛙种子类，继承自 GrassPokemon
class Bulbasaur(GrassPokemon):
    name = "Bulbasaur"
    # 修改：作业文档里对于攻击力的描述是35，不是默认给的50
    def __init__(self, hp:int =100, attack:int =35, defense:int =10) -> None:
        # 初始化 Bulbasaur 的属性
        super().__init__(hp, attack, defense, dodge_rate=0.1)

    def initialize_skills(self) -> list[Skill]:
        # 初始化技能，具体技能是 SeedBomb 和 ParasiticSeeds
        return [skills.SeedBomb(damage=50), skills.ParasiticSeeds(amount=10)]

class WaterPokemon(Pokemon):
    type = "Water"

    def type_effectiveness(self, opponent: Pokemon) -> float:
        if opponent.type == "Fire":
            return 2.0
        elif opponent.type == "Grass" or opponent.type == "Electric":
            return 0.5
        return 1.0
    # 水属性被动：受到伤害时，有 50% 的几率减免 30% 的伤害
    def receive_damage(self, damage: int) -> None:
        if random.random() < 0.5:
            damage = int(damage * 0.7)
            print("水属性触发伤害减免！")

        super().receive_damage(damage)

class FirePokemon(Pokemon):
    type = "Fire"

    def __init__(self, hp: int, attack: int, defense: int, dodge_rate: float = 0.0) -> None:
        super().__init__(hp, attack, defense, dodge_rate)
        self.buff_stacks = 0  # 层数

    def type_effectiveness(self, opponent: Pokemon) -> float:
        if opponent.type == "Grass":
            return 2.0
        elif opponent.type == "Water":
            return 0.5
        return 1.0
    # 火属性被动：每次造成伤害，叠加 10% 攻击力，最多 4 层
    def fire_attribute(self) -> None:
        if self.buff_stacks < 4:
            self.buff_stacks += 1
            self.attack = int(self.attack * 1.1)
            print(f"{self.name}'s attack increased to {self.attack}!")

    def deal_damage(self, opponent: Pokemon, damage: int, extra_dodge: float = 0.0) -> tuple[bool, int]:
        hit, actual_damage = super().deal_damage(opponent, damage, extra_dodge)
        # 如果造成了伤害，触发火属性被动
        if actual_damage > 0:
            self.fire_attribute()
        return hit, actual_damage
class ElectricPokemon(Pokemon):
    type = "Electric"

    def type_effectiveness(self, opponent: Pokemon) -> float:
        if opponent.type == "Water":
            return 2.0
        elif opponent.type == "Grass":
            return 0.5
        return 1.0
    # 电属性被动：当成功躲闪时，可以立即使用一次技能
    def after_dodge(self, opponent: Pokemon) -> None:
        if not opponent.alive:
            return
        if not self.skills or self.counterattacking:
            return
        print(f"{self.name}'s passive!")
        skill = random.choice(self.skills)
        self.counterattacking = True
        self.use_skill(skill, opponent)
        self.counterattacking = False

class Squirtle(WaterPokemon):
    name = "Squirtle"

    def __init__(self) -> None:
        super().__init__(80, 25, 20, 0.2)

    def initialize_skills(self) -> list[Skill]:
        return [skills.AquaJet(), skills.Shield()]

class Charmander(FirePokemon):
    name = "Charmander"

    def __init__(self) -> None:
        super().__init__(80, 35, 15, 0.1)

    def initialize_skills(self) -> list[Skill]:
        return [skills.Ember(), skills.FlameCharge()]

class Pikachu(ElectricPokemon):
    name = "Pikachu"

    def __init__(self) -> None:
        super().__init__(80, 35, 5, 0.3)

    def initialize_skills(self) -> list[Skill]:
        return [skills.Thunderbolt(), skills.QuickAttack()]

# 自行设计一只Cai喵，可爱捏，想养一只
class Cai(Pokemon):
    name = "Cai"
    type = "Normal"

    def __init__(self) -> None:
        super().__init__(90, 30, 10, 0.15)

    def type_effectiveness(self, opponent: Pokemon) -> float:
        return 1.0

    def initialize_skills(self) -> list[Skill]:
        return [skills.Scratch(), skills.Recovery()]