import random
from data import DIALOGUES, GIFT_EFFECTS, ENDINGS

class Character:
    def __init__(self, name: str, role: str, affinity: int = 0) -> None:
        self.name = name
        self.role = role
        self.affinity = affinity

    def change_affinity(self, value: int) -> None:
        self.affinity += value
        print(f"{self.name} 的好感度变化：{value}")
        print(f"当前好感度：{self.affinity}")

    def talk(self) -> None:
        dialogues = DIALOGUES[self.name]
        dialogue = random.choice(dialogues)
        print(f"{self.name}：{dialogue['text']}")
        print("1.", dialogue["optionA"])
        print("2.", dialogue["optionB"])
        choice = input("请选择：")
        if choice == "1":
            self.change_affinity(5)
        elif choice == "2":
            self.change_affinity(-  5)
        else:
            print("无效输入")

    def give_gift(self, gift: str) -> None:
        if gift not in GIFT_EFFECTS:
            return
        effects = GIFT_EFFECTS[gift]
        if self.name in effects:
            self.change_affinity(effects[self.name])
        elif "default" in effects:
            self.change_affinity(effects["default"])
        else:
            print(f"{self.name} 对 {gift} 没有反应。")

    def check_ending(self) -> None:
        if self.affinity >= 100:
            print(ENDINGS[self.name])
            return True
        else:
            return False
