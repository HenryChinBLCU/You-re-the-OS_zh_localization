import locale
import os
from os import path

import pygame
import i18n

from utils.resource_paths import get_assets_dir


pygame.font.init()

# 获取当前语言和资产目录
current_lang = i18n.current_language
_ASSETS_DIR = get_assets_dir()
_CJK_FONT_CANDIDATES = (
    'Microsoft YaHei',
    'SimHei',
    'PingFang SC',
    'Hiragino Sans GB',
    'Source Han Sans CN',
    'Source Han Sans SC',
    'Noto Sans CJK SC',
    'WenQuanYi Micro Hei',
    'Sarasa Gothic SC'
)


def _should_prefer_cjk_font():
    if os.environ.get('YTO_FORCE_CJK_FONT') == '1':
        return True
    lang_hint = os.environ.get('YOU_ARE_OS_LANG', '').lower()
    if lang_hint.startswith(('zh', 'ja', 'ko')):
        return True
    try:
        current_locale = locale.getlocale()
    except ValueError:
        current_locale = None
    if current_locale and current_locale[0]:
        prefix = current_locale[0].lower()
        return prefix.startswith(('zh', 'ja', 'ko'))
    return False


def _load_cjk_font(size):
    # 优先使用项目自带的 Zpix 像素字体（需将 Zpix.ttf 放到 assets 目录）
    zpix_path = path.join(_ASSETS_DIR, current_lang, 'zpix.ttf')
    try:
        if path.exists(zpix_path):
            return pygame.font.Font(zpix_path, size)
    except (FileNotFoundError, OSError):
        pass

    for font_name in _CJK_FONT_CANDIDATES:
        font_path = pygame.font.match_font(font_name)
        if font_path:
            try:
                return pygame.font.Font(font_path, size)
            except (FileNotFoundError, OSError):
                continue
    try:
        return pygame.font.SysFont('arialunicode', size)
    except Exception:  # pylint: disable=broad-except
        return pygame.font.SysFont(None, size)


def _create_font(asset_file, size):
    if _should_prefer_cjk_font():
        font = _load_cjk_font(size)
        if font:
            return font
    asset_path = path.join(_ASSETS_DIR, current_lang, asset_file)
    try:
        return pygame.font.Font(asset_path, size)
    except (FileNotFoundError, OSError):
        pass
    return _load_cjk_font(size)


FONT_PRIMARY_SMALL = _create_font('VT323-Regular.ttf', 14)
FONT_PRIMARY_MEDIUM = _create_font('VT323-Regular.ttf', 20)
FONT_PRIMARY_LARGE = _create_font('VT323-Regular.ttf', 24)
FONT_PRIMARY_XLARGE = _create_font('VT323-Regular.ttf', 30)
FONT_PRIMARY_XXLARGE = _create_font('VT323-Regular.ttf', 40)

FONT_SECONDARY_XXXSMALL = _create_font('VictorMono-Regular.ttf', 8)
FONT_SECONDARY_XXSMALL = _create_font('VictorMono-Regular.ttf', 9)
FONT_SECONDARY_XSMALL = _create_font('VictorMono-Regular.ttf', 12)
FONT_SECONDARY_SMALL = _create_font('VictorMono-Regular.ttf', 14)
FONT_SECONDARY_MEDIUM = _create_font('VictorMono-Regular.ttf', 20)
