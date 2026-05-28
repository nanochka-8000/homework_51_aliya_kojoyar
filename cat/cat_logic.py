import random


class Cat:

    AVATAR_HAPPY = 'cat/images/happy.jpg'
    AVATAR_NEUTRAL = 'cat/images/neutral.jpg'
    AVATAR_SAD = 'cat/images/sad.jpg'

    def __init__(self, name):
        self.name = name
        self.age = 1
        self.fullness = 40
        self.happiness = 40
        self.is_sleeping = False

    @property
    def avatar(self):
        if self.happiness > 70:
            return self.AVATAR_HAPPY
        elif self.happiness > 30:
            return self.AVATAR_NEUTRAL
        else:
            return self.AVATAR_SAD


    def _clamp(self):
        self.fullness = max(0, min(100, self.fullness))
        self.happiness = max(0, min(100, self.happiness))


    def feed(self):
        if self.is_sleeping:
            return
        self.fullness += 15
        self.happiness += 5
        if self.fullness > 100:
            self.happiness -= 30
        self._clamp()

    def play(self):
        if self.is_sleeping:
            self.is_sleeping = False
            self.happiness -= 5
        else:
            self.happiness += 15
            self.fullness -= 10
            if random.randint(1, 3) == 1:
                self.happiness = 0
        self._clamp()

    def sleep(self):
        self.is_sleeping = True


    def to_dict(self):
        return {
            'name': self.name,
            'age': self.age,
            'fullness': self.fullness,
            'happiness': self.happiness,
            'is_sleeping': self.is_sleeping,
        }

    @classmethod
    def from_dict(cls, data):
        cat = cls(data['name'])
        cat.age = data['age']
        cat.fullness = data['fullness']
        cat.happiness = data['happiness']
        cat.is_sleeping = data['is_sleeping']
        return cat
