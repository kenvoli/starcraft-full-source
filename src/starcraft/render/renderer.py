import pygame

TILE = 16


class Renderer:
    def __init__(self, screen) -> None:
        self.screen = screen

    def draw(self, world) -> None:
        self.screen.fill((12, 14, 18))
        for u in world.units:
            color = (80, 160, 255) if u.owner == 0 else (230, 70, 70)
            pygame.draw.circle(self.screen, color, (int(u.x * TILE), int(u.y * TILE)), 6)
