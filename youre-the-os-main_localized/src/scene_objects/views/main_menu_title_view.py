from os import path
import pygame

from game_info import TITLE
from engine.drawable import Drawable
from ui.fonts import FONT_PRIMARY_XXLARGE
from window_size import WINDOW_WIDTH
from utils.resource_paths import get_assets_dir
import i18n

# 获取当前语言
current_lang = i18n.current_language
# 根据当前语言加载图标
_icon_image = pygame.image.load(path.join(get_assets_dir(), current_lang, 'icon.png'))


class MainMenuTitleView(Drawable):
    def __init__(self, main_menu_title):
        self._main_menu_title = main_menu_title
        super().__init__()

        self._icon = _icon_image
        # 在视图构造时再调用 _()，使标题随当前语言变化
        self._text = FONT_PRIMARY_XXLARGE.render(_(TITLE), True, (61, 154, 226))

    @property
    def width(self):
        return WINDOW_WIDTH

    @property
    def height(self):
        return self._icon.get_height() + self._text.get_height() + 20

    def draw(self, surface):
        surface.blit(self._icon, (self.x + (self.width -
                     self._icon.get_width()) / 2, self.y))
        surface.blit(self._text,
                     (self.x + (self.width - self._text.get_width()) / 2,
                      self.y + self._icon.get_height() + 20))
