from os import path
import pygame

from scene_objects.views.process_view import ProcessView
from utils.resource_paths import get_assets_dir
import i18n

# 获取当前语言和资产目录
current_lang = i18n.current_language
assets_dir = get_assets_dir()

_icon = pygame.image.load(path.join(assets_dir, current_lang, 'crown_emoji.png'))

class PriorityProcessView(ProcessView):
    def draw(self, surface):
        super().draw(surface)
        surface.blit(_icon, (self._x + 2, self._y + 34))
