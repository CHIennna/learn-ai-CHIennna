# Pokémon Battle System

## 项目简介

本项目为 west2-online 2026 AI 学习路线 Foundation 1 的宝可梦对战作业，在基本代码的基础上逐步扩展，学习 Python 面向对象编程及模块化设计。

## 核心模块

| 文件         | 职责                                     |
| ------------ | ---------------------------------------- |
| `pokemon.py` | 管理宝可梦的属性、生命值、技能及状态效果 |
| `skills.py`  | 定义技能接口及具体技能行为               |
| `effects.py` | 定义状态效果、持续时间与结算逻辑         |

## 面向对象设计

### Pokemon

`Pokemon` 是宝可梦的基础类，维护当前生命值、最大生命值、攻击力、防御力、存活状态、技能列表和状态效果列表。宝可梦个体通过继承提供名称、属性和专属技能。

结算顺序暂定为：属性克制 → 水属性减伤 → 防御力抵消 → 护盾减伤 → 扣除 HP。
暂定麻痹会延迟蓄力技能释放。

### 属性继承与克制

将 `GlassPokemon`、`Glass` 更名为 `GrassPokemon`、`Grass`，新增 `WaterPokemon`、`FirePokemon`、`ElectricPokemon`，通过重写 `type_effectiveness()` 返回攻击者对目标的倍率。

| 攻击方 / 防守方 | 草   | 火   | 水   | 电   |
| --------------- | ---- | ---- | ---- | ---- |
| 草              | 1.0  | 0.5  | 2.0  | 2.0  |
| 火              | 2.0  | 1.0  | 0.5  | 1.0  |
| 水              | 0.5  | 2.0  | 1.0  | 0.5  |
| 电              | 0.5  | 1.0  | 2.0  | 1.0  |

草属性通过 `begin()` 调用 `grass_attribute()`，复用 `heal_self()` 恢复最大 HP 的 10%，向下取整。妙蛙种子的攻击力调整为作业规定的 35。水属性通过重写 receive_damage() 实现 50% 概率减免 30% 原始伤害，再调用 super().receive_damage()。火属性通过重写 deal_damage() 实现攻击力叠加，造成 HP 损失后，增加一层，最多四层，逐次增长并取整。

### Skill

每个技能封装为独立对象。宝可梦通过 `use_skill()` 调用技能的 `execute()` 方法，将具体技能行为交给相应的技能类处理，避免在宝可梦类中集中编写所有技能逻辑。

技能的 `execute(user, opponent)` 接口区分技能对象、使用者和目标。

新增 `AquaJet` 技能，以使用者攻击力的 1.4 倍计算基础伤害，再交由目标的 `receive_damage()` 处理防御减免。新增火花 Ember 的方案，采用当前攻击力作为基础伤害，实际扣血后以 10% 概率添加 BurnEffect。

### Effect

状态效果封装为独立对象，包含持续时间及具体效果。`Pokemon` 持有状态效果列表，并通过 `apply_status_effect()` 依次结算效果、更新持续时间和移除已经结束的状态。

 `PoisonEffect` 和 `HealEffect` 分别保存伤害量与治疗量，继承 `Effect` 的持续时间管理。状态的 `apply()` 负责执行效果，持续时间递减和过期移除由 `Pokemon.apply_status_effect()` 统一负责。

新增 `BurnEffect`，每次结算扣除 10 点生命值，共结算 2 次。为区别普通攻击与持续伤害，在 `Pokemon` 中增加 `receive_status_damage()`，直接扣除生命值，不经过防御减免。