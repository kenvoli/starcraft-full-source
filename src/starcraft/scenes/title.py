"""Title screen: full-screen key art from ui.atlas."""
import pygame

from starcraft.scenes.base import Scene

KEY_ART_PAGE = "title"
MUSIC_FADE_MS = 1500


class TitleScene(Scene):
    def __init__(self, game, res: dict) -> None:
        super().__init__(game)
        self.res = res
        self.art = self._fit(res["ui"].surface(KEY_ART_PAGE), game.screen.get_size())
        if pygame.mixer.get_init():
            pygame.mixer.music.fadeout(MUSIC_FADE_MS)

    @staticmethod
    def _fit(surface, size):
        sw, sh = surface.get_size()
        scale = min(size[0] / sw, size[1] / sh)
        return pygame.transform.smoothscale(surface, (int(sw * scale), int(sh * scale)))

    def handle_event(self, event) -> None:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.game.running = False

    def draw(self, screen) -> None:
        screen.fill((0, 0, 0))
        w, h = screen.get_size()
        screen.blit(self.art, self.art.get_rect(center=(w // 2, h // 2)))
