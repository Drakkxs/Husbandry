import pygame
import math
import random

class Player:
    def __init__(self):
        self.player = pygame.Surface([10, 10]);
        self.player.fill([255, 0, 255]);
        self.timer = 0;
        self.cellSize = 10;
        self.x = 0;
        self.y = 0;

    def clamp(n, max0=0, min0=0):
        return max(min0, min(n, max0));

    def tick(self, size):
        self.timer += 1;
        if self.timer % 20 != 0: 
            return;
        keycodes = pygame.key.get_pressed();
        player_size = self.player.get_size();
        cell = self.cellSize;
        if keycodes[pygame.K_w]:
            self.y = Player.clamp(self.y - cell, size[1] - player_size[1]);
        if keycodes[pygame.K_s]:
            self.y = Player.clamp(self.y + cell, size[1] - player_size[1]);
        if keycodes[pygame.K_a]:
            self.x = Player.clamp(self.x - cell, size[0] - player_size[0]);
        if keycodes[pygame.K_d]:
            self.x = Player.clamp(self.x + cell, size[0] - player_size[0]);
