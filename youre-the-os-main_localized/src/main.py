import asyncio
from os import path

import i18n  # noqa: F401  # 先初始化翻译环境，确保 `_` 可用
from engine.game_manager import GameManager
from engine.window_config import WindowConfig
from game_info import TITLE
from scenes.how_to_play import HowToPlay
from scenes.main_menu import MainMenu
from utils.resource_paths import get_assets_dir
from window_size import WINDOW_SIZE

async def main():
    game_manager = GameManager()
    # 获取当前语言和资产目录
    current_lang = i18n.current_language
    assets_dir = get_assets_dir()
    # 窗口标题在运行时再经过 _() 翻译，避免在导入阶段就被“定死”为英文
    game_manager.window_config = WindowConfig(WINDOW_SIZE, _(TITLE), path.join(assets_dir, current_lang, 'icon.png'))

    main_menu_scene = MainMenu()
    how_to_play_scene = HowToPlay()

    game_manager.register_scene(main_menu_scene)
    game_manager.register_scene(how_to_play_scene)

    game_manager.startup_scene = main_menu_scene
    await game_manager.play()

asyncio.run(main())
