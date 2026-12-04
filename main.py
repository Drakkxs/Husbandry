import asyncio, platform, sys
import pygame
import scripts.sheep as Sheep

pygame.init()
screen = pygame.display.set_mode((192, 144))

if sys.platform == "emscripten":
    platform.window.canvas.style.imageRendering = "pixelated"

async def main():
    clock = pygame.time.Clock()

    sheepList = []
    for i in range(10):
        sheepList.append(Sheep.Sheep())
        sheepList[i].randomizePositions()

    sheepList = Sheep.SheepHandler.SortSheep(sheepList)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        for i in sheepList:
            i.tickSheep()
            screen.blit(i.renderSheep(), (i.pos["x"], i.pos["y"]))

        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)



asyncio.run(main())
pygame.quit()

