import random
from typing import TYPE_CHECKING
import effects

if TYPE_CHECKING:
    from pokemon import Pokemon


class Skill:
    name: str

    def __init__(self) -> None:
        pass

    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        raise NotImplementedError

    def __str__(self) -> str:
        return f"{self.name}"


class SeedBomb(Skill):
    name = "Seed Bomb"

    def __init__(self, damage: int, activation_chance: int = 15) -> None:
        super().__init__()
        self.damage = damage
        self.activation_chance = activation_chance  # 确保激活几率被正确初始化

    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        # 造成伤害
        hit, damage = user.deal_damage(opponent, self.damage)

        if hit and opponent.alive:
            if random.randint(1, 100) <= self.activation_chance:
                # poison_damage = opponent.max_hp * 0.1 会产生float，poisoneffect要求int
                poison_damage = opponent.max_hp // 10
                opponent.add_status_effect(effects.PoisonEffect(poison_damage))
                print(f"{opponent.name} is poisoned by {self.name}!")
            else:
                print(f"{self.name} did not poison {opponent.name} this time.")


class ParasiticSeeds(Skill):
    name = "Parasitic Seeds"

    def __init__(self, amount: int) -> None:
        super().__init__()
        self.amount = amount

    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        # 给使用者添加治疗效果
        user.add_status_effect(effects.HealEffect(self.amount, 3))
        print(f"{user.name} heals {self.amount} HP with {self.name}")

        # 给对手添加中毒效果
        opponent.add_status_effect(effects.PoisonEffect(self.amount, 3))
        print(f"{opponent.name} is poisoned by {self.name}!")

class AquaJet(Skill):
    name = "Aqua Jet"

    def __init__(self, multiplier: float = 1.4) -> None:
        super().__init__()
        self.multiplier = multiplier

    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        damage = int(user.attack * self.multiplier)
        user.deal_damage(opponent, damage)

class Ember(Skill):
    name = "Ember"

    def __init__(self, activation_chance: int = 10) -> None:
        super().__init__()
        self.activation_chance = activation_chance

    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        hit, damage = user.deal_damage(opponent, user.attack)

        if hit and opponent.alive:# 攻击命中
            if random.randint(1, 100) <= self.activation_chance:
                opponent.add_status_effect(effects.BurnEffect())

class Thunderbolt(Skill):
    name = "Thunderbolt"

    def __init__(self, multiplier: float = 1.4, activation_chance: int = 10) -> None:
        super().__init__()
        self.multiplier = multiplier
        self.activation_chance = activation_chance

    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        hit, damage = user.deal_damage(opponent, int(user.attack*self.multiplier))

        if hit and opponent.alive:# 攻击命中
            if random.randint(1, 100) <= self.activation_chance:
                opponent.add_status_effect(effects.ParalysisEffect())
                print(f"{opponent.name} is paralyzed!")

class QuickAttack(Skill):
    name = "Quick Attack"

    def __init__(self, multiplier: float = 1.0, activation_chance: int = 10) -> None:
        super().__init__()
        self.multiplier = multiplier
        self.activation_chance = activation_chance

    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        damage = int(user.attack * self.multiplier)
        user.deal_damage(opponent, damage)

        if not opponent.alive:
            return

        # 触发第二次攻击
        if random.randint(1,100) <= self.activation_chance:
            print(f"{self.name} attacks again!")
            user.deal_damage(opponent, int(user.attack*self.multiplier))

class Shield(Skill):
    name = "Shield"

    def __init__(self, rate: float = 0.5) -> None:
        super().__init__()
        self.rate = rate

    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        user.add_status_effect(effects.ShieldEffect(self.rate))
        print(f"{user.name} creates a shield!")

class FlameCharge(Skill):
    name = "Flame Charge"

    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        if user.counterattacking:
            return

        # 第一次使用，蓄力状态
        if user.charging_skill is not self:
            user.charging_skill = self
            print(f"{user.name} is charging!")
            return

        # 第二次使用，结束蓄力并发动攻击
        user.charging_skill = None

        hit, damage = user.deal_damage(opponent, user.attack * 3, 0.2)

        if hit and opponent.alive:
            if random.randint(1, 100) <= 80:
                opponent.add_status_effect(effects.BurnEffect())

class Scratch(Skill):
    name = "Scratch"

    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        user.deal_damage(opponent, user.attack)

class Recovery(Skill):
    name = "Recovery"

    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        user.heal_self(20)