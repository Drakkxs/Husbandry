import pygame
import random

pygame.init()
screen = pygame.display.set_mode((192, 144))

def imgLoad(Name):
    return pygame.image.load(f"assets/sheep/{Name}.png").convert_alpha()


class Sheep:
    def __init__(self, Stats={"Glutton": 0, "DirtLover": 0, "Fluffy": 0, "Size": 1, "Unassigned": True}):
        self.Name = ""
        self.Color = pygame.Color(255, 255, 255)
    
        self.Hunger = 0
        self.Cleanliness = 0
        self.Wool = 50
        self.Age = 0

        self.pos = {"x": 0, "y": 0}

        self.UrgentNeed = ""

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
        return {"Glutton": Glutton, "DirtLover": DirtLover, "Fluffy": Fluffy, "Size": random.randint(0,4) / 40 + 0.8}

    def tickSheep(self):
        self.Hunger += self.Stats["Glutton"] / 10
        self.Cleanliness += self.Stats["DirtLover"] / 10
        self.Wool += self.Stats["Fluffy"] / 10
        self.Age += 0.1

        Needs = {"Hunger": self.Hunger, "Cleanliness": self.Cleanliness, "Wool": (self.Wool - 50)*2}
        SortedNeeds = (sorted(Needs.items(), key=lambda item: item[1], reverse=True))
        MostNeededStat = SortedNeeds[0][0]
        MostNeededNum = SortedNeeds[0][1]
        if MostNeededStat == "Hunger" and MostNeededNum > 50:
            self.UrgentNeed = "Hunger"
        elif MostNeededStat == "Cleanliness" and MostNeededNum > 65:
            self.UrgentNeed = "Cleanliness"
        elif MostNeededStat == "Wool" and MostNeededNum > 80:
            self.UrgentNeed = "Wool"
        else:
            self.UrgentNeed = ""
        if Needs["Hunger"] > 50 and Needs["Cleanliness"] > 65 and 2 * (Needs["Wool"] - 50) > 80:
            self.UrgentNeed = "Alert"

    def renderSheep(self):
        Sprite = pygame.Surface((16,16)).convert_alpha()
        FullSprite = pygame.Surface((16,32)).convert_alpha()

        Sprite.blit(SheepHandler.SheepSprites["Base"], (0,0))
        WoolLevel = "None" if (self.Wool < 25 or self.Age < 0) else ("Normal" if (self.Wool < 80) else "Fluffy")
        if WoolLevel != "None":
            Sprite.blit(SheepHandler.SheepSprites["Wool"][WoolLevel], (0,0))
        if self.Cleanliness > 65:
            Sprite.blit(SheepHandler.SheepSprites["Dirt"][WoolLevel], (0,0))

        Sprite = pygame.transform.scale(Sprite, (16 * self.Stats["Size"],16 * self.Stats["Size"]))
        #FullSprite.blit(Sprite, (0,16 * ((1 - self.Stats["Size"]) * -1)))
        FullSprite.blit(Sprite, (0,16))

        if self.UrgentNeed != "":
            FullSprite.blit(SheepHandler.BubbleSprites["Base"], (0,0))
            FullSprite.blit(SheepHandler.BubbleSprites["Alerts"][self.UrgentNeed], (0,0))
            
            

        return FullSprite


class SheepHandler:
    SheepSprites = {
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

    BubbleSprites = {
        "Base": imgLoad("Bubble"),
        "Alerts": {
            "Alert": imgLoad("Bubble-Alert"),
            "Hunger": imgLoad("Bubble-Wheat"),
            "Cleanliness": imgLoad("Bubble-Soap"),
            "Wool": imgLoad("Bubble-Scissors")
        }
    }

    def SortSheep(list: list[Sheep]):
        return sorted(list, key=lambda item: item.pos["y"])