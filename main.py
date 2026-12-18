import asyncio, platform, sys
import pygame

pygame.init()
screen = pygame.display.set_mode((192, 144))


import scripts.sheep as Sheep
import scripts.player as PlayerClass

if sys.platform == "emscripten":
    platform.window.canvas.style.imageRendering = "pixelated"

async def main():
    clock = pygame.time.Clock()
    sheepList = []
    for i in range(10):
        sheepList.append(Sheep.Sheep())
        sheepList[i].randomizePositions()

    sheepList = Sheep.SheepHandler.SortSheep(sheepList)

    Player = PlayerClass.Player()
    
    running = True
    while running:
        screen.fill([0, 0, 0])
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        for i in sheepList:
            i.tickSheep()
            screen.blit(i.renderSheep(), (i.pos["x"], i.pos["y"]))

        Player.tick(screen.get_size())
        screen.blit(Player.player, (Player.x, Player.y))

        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)



asyncio.run(main())
pygame.quit()

