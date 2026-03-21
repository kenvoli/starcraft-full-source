import pygame

from starcraft.config import RENDER_FPS, SCREEN_SIZE, TITLE


class Game:
    def __init__(self, size=SCREEN_SIZE) -> None:
        pygame.init()
        pygame.display.set_caption(TITLE)
        self.screen = pygame.display.set_mode(size)
        self.clock = pygame.time.Clock()
        self.running = True

        from starcraft.scenes.loading import LoadingScene

        self.scene = LoadingScene(self)

    def change(self, scene) -> None:
        self.scene = scene

    def run(self) -> None:
        while self.running:
            dt = self.clock.tick(RENDER_FPS) / 1000.0
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                else:
                    self.scene.handle_event(event)
            self.scene.update(dt)
            self.scene.draw(self.screen)
            pygame.display.flip()
        pygame.quit()
