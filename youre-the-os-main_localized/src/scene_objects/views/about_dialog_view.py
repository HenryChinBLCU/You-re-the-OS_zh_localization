import pygame
import builtins

# 直接使用builtins._作为翻译函数，避免局部变量引用问题

from game_info import TITLE, VERSION, COPYRIGHT_YEAR
from engine.drawable import Drawable
from ui.color import Color
from ui.fonts import FONT_PRIMARY_XXLARGE, FONT_SECONDARY_SMALL, FONT_SECONDARY_XSMALL


class AboutDialogView(Drawable):
    def __init__(self, about_dialog):
        self.about_dialog = about_dialog
        super().__init__()

    def _render_texts(self):
        """渲染所有文本，每次调用都会使用当前语言设置"""
        self._title_text = FONT_PRIMARY_XXLARGE.render(
            builtins._(TITLE), True, Color.WHITE)
        self._version_text = FONT_SECONDARY_SMALL.render(
            builtins._('Version ') + VERSION, True, Color.WHITE)
        self._copyright_text = FONT_SECONDARY_SMALL.render(
            '© ' + COPYRIGHT_YEAR + ' Pier-Luc Brault', True, Color.WHITE)

        # 本地化团队文本多行分开展示
        self._localization_team_texts = [
            FONT_SECONDARY_XSMALL.render(builtins._('Localization Team'), True, Color.WHITE),
            FONT_SECONDARY_XSMALL.render(builtins._('Henry Chin from Beijing Language and Culture University'), True, Color.WHITE),
            FONT_SECONDARY_XSMALL.render(builtins._('Neil Fan from Beijing Language and Culture University'), True, Color.WHITE),
        ]
        self._license_text = FONT_SECONDARY_XSMALL.render(
            builtins._('This game is published under the GNU General Public License Version 3.'),
            True,
            Color.WHITE)
        self._license_url_text = FONT_SECONDARY_XSMALL.render(
            '<https://www.gnu.org/licenses/gpl-3.0.html>', True, Color.WHITE)
        self._asset_credits_title = FONT_SECONDARY_XSMALL.render(
            builtins._('Asset Credits and Licenses:'), True, Color.WHITE)
        self._asset_credits = [
            FONT_SECONDARY_XSMALL.render(
                builtins._('Game icon/logo: original image by Muhammat Sukirman (CC BY 3.0).'),
                True,
                Color.WHITE),
            FONT_SECONDARY_XSMALL.render(
                builtins._('English primary font: VT323 by Peter Hull (SIL Open Font License).'),
                True,
                Color.WHITE),
            FONT_SECONDARY_XSMALL.render(
                builtins._('English secondary font: Victor Mono by Rune Bjørnerås (SIL Open Font License).'),
                True,
                Color.WHITE),
            FONT_SECONDARY_XSMALL.render(
                builtins._('Chinese font: Zpix (最像素) by SolidZORO'),
                True,
                Color.WHITE),
            FONT_SECONDARY_XSMALL.render(
                builtins._('(see license & pricing at https://github.com/SolidZORO/zpix-pixel-font).'),
                True,
                Color.WHITE),
            FONT_SECONDARY_XSMALL.render(
                builtins._('All emojis are from OpenMoji.org (CC BY-SA 4.0).'),
                True,
                Color.WHITE),
            FONT_SECONDARY_XSMALL.render(
                builtins._('Image in the "YOU GOT REBOOTED!" dialog is by Aleksandar Cvetanović (CC0).'),
                True,
                Color.WHITE),
        ]

    @property
    def width(self):
        return 540

    @property
    def height(self):
        return 540

    def draw(self, surface):
        # 每次绘制前重新渲染文本，确保使用当前语言设置
        self._render_texts()
        
        y = self.y + 40

        pygame.draw.rect(surface, Color.WHITE, pygame.Rect(
            self.x, self.y, self.width, self.height), border_radius=3)
        pygame.draw.rect(
            surface,
            (70,
             70,
             70),
            pygame.Rect(
                self.x + 2,
                self.y + 2,
                self.width - 4,
                self.height - 4),
            border_radius=3)

        surface.blit(self._title_text, (self.x + (self.width -
                     self._title_text.get_width()) / 2, self.y + 30))

        y += self._title_text.get_height() + 20
        surface.blit(self._version_text, (
            self.x + (self.width - self._version_text.get_width()) / 2,
            y
        ))

        y += self._version_text.get_height() + 20
        surface.blit(self._copyright_text, (
            self.x + (self.width - self._copyright_text.get_width()) / 2,
            y
        ))

        # 版权下方显示本地化团队，上下留空行
        y += self._copyright_text.get_height() + 20
        for team_line in self._localization_team_texts:
            surface.blit(team_line, (self.x + (self.width - team_line.get_width()) / 2, y))
            y += team_line.get_height() + 2  # 行距2像素，如需更大可调
        y += 18  # 行组与后续内容视觉间隔
        surface.blit(self._license_text, (
            self.x + (self.width - self._license_text.get_width()) / 2,
            y
        ))

        y += self._license_text.get_height() + 10
        surface.blit(self._license_url_text, (
            self.x + (self.width - self._license_url_text.get_width()) / 2,
            y
        ))

        y += self._license_url_text.get_height() + 40
        surface.blit(self._asset_credits_title, (
            self.x + (self.width - self._asset_credits_title.get_width()) / 2,
            y
        ))

        y += self._asset_credits_title.get_height() + 10
        for text in self._asset_credits:
            surface.blit(text, (
                self.x + (self.width - text.get_width()) / 2,
                y
            ))
            y += text.get_height() + 5
