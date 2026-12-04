import pygame
import random

def imgLoad(Name):
    return pygame.image.load(f"assets/sheep/{Name}.png").convert_alpha()
class Sheep:
    def __init__(self, Stats={"Glutton": 0, "DirtLover": 0, "Fluffy": 0, "Unassigned": True}):
        self.Name = ""
        self.Color = pygame.Color(255, 255, 255)
    
        self.Hunger = 0
        self.Cleanliness = 0
        self.Wool = 50
        self.Age = 0

        self.pos = {"x": 0, "y": 0}

        self.UrgentNeed = ""

        self.Sprites = {
            "Base": imgLoad("Sheep"), 
            "Wool": {
                "Normal": imgLoad("Wool-Normal"), 
                "Fluffy": imgLoad("Wool-TooMuch")
                    },
            "Dirt": {
                "None": imgLoad("Dirt-None"),
                "Normal": imgLoad("Dirt-Normal"),
                "Fluffy": imgLoad("Dirt-TooMuch")
                    }
        }

        if ("Unassigned" in Stats):
            Stats = self.randomizeStats()
        self.Stats = Stats

    def randomizePositions(self):
        self.pos = {"x": random.randrange(0,100), "y": random.randrange(0,100)}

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

    def tickSheep(self):
        self.Hunger += self.Stats["Glutton"] / 10
        self.Cleanliness += self.Stats["DirtLover"] / 10
        self.Wool += self.Stats["Fluffy"] / 10
        self.Age += 0.1

        Needs = {"Hunger": self.Hunger, "Cleanliness": self.Cleanliness, "Wool": self.Wool - 50}
        Needs = (sorted(Needs.items(), key=lambda item: item[1], reverse=True))
        MostNeededStat = Needs[0][0]
        MostNeededNum = Needs[0][1]
        if MostNeededStat == "Hunger" and MostNeededNum > 50:
            self.UrgentNeed = "Hunger"
        elif MostNeededStat == "Cleanliness" and MostNeededNum > 65:
            self.UrgentNeed = "Cleanliness"
        elif MostNeededStat == "Wool" and MostNeededNum + 50 > 80:
            self.UrgentNeed = "Wool"
        else:
            self.UrgentNeed = ""

    def renderSheep(self):
        Sprite = pygame.Surface((16,16)).convert_alpha()

        Sprite.blit(self.Sprites["Base"], (0,0))
        WoolLevel = "None" if (self.Wool < 25) else "Normal" if (self.Wool < 80) else "Fluffy"
        if WoolLevel != "None":
            Sprite.blit(self.Sprites["Wool"][WoolLevel], (0,0))
        if self.Cleanliness > 65:
            Sprite.blit(self.Sprites["Dirt"][WoolLevel], (0,0))

        return Sprite.convert_alpha()
