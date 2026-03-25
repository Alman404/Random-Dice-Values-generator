import random

class dice: 

    def roll(self):
        self.roll = random.randint(1, 6)
        self.roll = random.randint(1, 6)
        return self.roll
    


dice1 = dice()
dice2 = dice()

print(dice1.roll(),",",dice2.roll())

