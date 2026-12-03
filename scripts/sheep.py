import pygame
import random

class Sheep:
    def __init__(self, Stats={"Glutton": 0, "DirtLover": 0, "Fluffy": 0, "Unassigned": True}):
        self.Name = ""
        self.Color = pygame.Color(255, 255, 255)
    
        self.Hunger = 0
        self.Cleanliness = 0
        self.Wool = 0

        if ("Unassigned" in Stats):
            Stats = self.randomizeStats()
        self.Stats = Stats

    def statLimiter(stat, max):
        return round((stat / max) * 100) / 100

    def randomizeStats(self):
        Glutton = random.randrange(1,100)
        DirtLover = random.randrange(1,100)
        Fluffy = random.randrange(1,100)
        Max = Glutton + DirtLover + Fluffy
        Glutton = Sheep.statLimiter(Glutton, Max)
        DirtLover = Sheep.statLimiter(DirtLover, Max)
        Fluffy = Sheep.statLimiter(Fluffy, Max)
        return {"Glutton": Glutton, "DirtLover": DirtLover, "Fluffy": Fluffy}

for i in range(10):
    print(Sheep().Stats)