import asyncio, platform, sys
import pygame

pygame.init()
screen = pygame.display.set_mode((192, 144))

if sys.platform == "emscripten":
    platform.window.canvas.style.imageRendering = "pixelated"

async def main():
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


    pygame.display.flip()
    clock.tick(60)
    await asyncio.sleep(0)

asyncio.run(main())
pygame.quit()

