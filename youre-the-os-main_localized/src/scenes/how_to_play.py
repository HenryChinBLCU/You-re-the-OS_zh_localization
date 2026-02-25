from os import path

import pygame

import i18n  # noqa: F401  # 确保导入本模块时已初始化 `_`
from ui.color import Color
from engine.scene import Scene
from scene_objects.button import Button
from scene_objects.how_to_play_part import HowToPlayPart
from utils.resource_paths import get_assets_dir

def make_how_to_play_parts():
    # 获取当前语言和资产目录
    current_lang = i18n.current_language
    assets_dir = get_assets_dir()
    
    return [
        HowToPlayPart(
            [
                _('In this game, you are the operating system of a computer.'),
                _('You have to manage processes, memory, and input/output (I/O) events.')
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_0_0.png'))
            ]
        ),
        HowToPlayPart(
            [
                _('At the top of the screen, you can see your CPUs.')
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_1_0.png'))
            ]
        ),
        HowToPlayPart(
            [
                _('Under your CPUs, you have the list of your idle processes.')
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_2_0.png'))
            ]
        ),
        HowToPlayPart(
            [
                _('You can click on an idle process to assign it to an available CPU.'),
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_3_0.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_3_1.png'))
            ]
        ),
        HowToPlayPart(
            [
                _('The same way, you can click on a running process to remove it from its CPU.'),
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_4_0.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_4_1.png'))
            ]
        ),
        HowToPlayPart(
            [
                _('Over time, idle processes go through 6 starvation levels. Each starvation level is represented by a different color and emoji.'), # pylint: disable=line-too-long
                _('Assigning a process to a CPU allows it to go back to the first starvation level after a certain time.') # pylint: disable=line-too-long
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_5_0.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_5_1.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_5_2.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_5_3.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_5_4.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_5_5.png'))
            ]
        ),
        HowToPlayPart(
            [
                _('Some processes have a crown emoji. These are priority processes.'), # pylint: disable=line-too-long
                _('Priority processes require more CPU time. When idle, they go through starvation levels faster than normal processes.') # pylint: disable=line-too-long
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_6_0.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_6_1.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_6_2.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_6_3.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_6_4.png')),
            ],
            animation_interval=600
        ),
        HowToPlayPart(
            [
                _('Starvation levels help you know which processes have been idle the longest. When a process stays idle for too long, it dies.'), # pylint: disable=line-too-long
                _('the user becomes impatient and kills it. Your job is to avoid this by swapping processes in and out of CPUs.') # pylint: disable=line-too-long
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_7_0.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_7_1.png'))
            ]
        ),
        HowToPlayPart(
            [
                _('A process can also terminate gracefully. In that case, you can simply remove it by clicking on it.') # pylint: disable=line-too-long
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_8_0.png'))
            ]
        ),
        HowToPlayPart(
            [
                _('Sometimes, a running process becomes blocked because it is waiting for an I/O event.'),
                _('Blocked processes waste CPU time. It is a good idea to remove them from their CPU until they are unblocked.') # pylint: disable=line-too-long
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_9_0.png'))
            ]
        ),
        HowToPlayPart(
            [
                _('When you have blocked processes, watch the I/O event bar.'),
                _('Make sure to click on it when it has events, otherwise your blocked processes will stay blocked until they starve.') # pylint: disable=line-too-long
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_10_0.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_10_1.png'))
            ]
        ),
        HowToPlayPart(
            [
                _('You also have to manage memory! Processes create memory pages when they run.'),
                _('Pages that are currently in use appear in white. Currently unused pages appear in grey.') # pylint: disable=line-too-long
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_11_0.png'))
            ]
        ),
        HowToPlayPart(
            [
                _('Sometimes, you will run out of RAM and new pages will be written on disk.'),
                _('You can move pages between RAM and disk by clicking on them. A small delay will be involved.') # pylint: disable=line-too-long
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_12_0.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_12_1.png'))
            ]
        ),
        HowToPlayPart(
            [
                _('Processes can only use pages from RAM. A process will blink if trying to use pages that are on disk.'), # pylint: disable=line-too-long
                _('This is when you need to swap pages! The pages that the process is trying to access will also blink.') # pylint: disable=line-too-long
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_13_0.png')),
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_13_1.png'))
            ],
            animation_interval=200
        ),
        HowToPlayPart(
            [
                _("If you don\'t swap a process' pages when needed, the process will eventually starve and get killed."), # pylint: disable=line-too-long
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_14_0.png'))
            ],
            animation_interval=200
        ),
        HowToPlayPart(
            [
                _('Once the number of killed processes reaches 10, the user gets really angry and reboots you.'), # pylint: disable=line-too-long
                _('The game is then over. Your goal is to survive as long as possible without getting rebooted!') # pylint: disable=line-too-long
            ],
            [
                pygame.image.load(path.join(assets_dir, current_lang, 'how_to_play_15_0.png'))
            ]
        )
    ]


class HowToPlay(Scene):
    def __init__(self):
        super().__init__('how_to_play')

        self.background_color=Color.LIGHT_GREY

        self._parts = []
        self._current_part_id = 0
        self._previous_button = None
        self._next_button = None

    def setup(self):
        self._scene_objects = []

        # 每次setup时重新用当前语言生成_parts
        self._parts = make_how_to_play_parts()

        self._current_part_id = 0
        self._scene_objects.append(self._parts[self._current_part_id])

        self._previous_button = Button('<', self._go_to_previous_part)
        self._previous_button.view.set_xy(
            52,
            self.screen.get_height() - 78
        )
        self._scene_objects.append(self._previous_button)

        self._next_button = Button('>', self._go_to_next_part)
        self._next_button.view.set_xy(
            self.screen.get_width() - self._next_button.view.width - 52,
            self.screen.get_height() - 78
        )
        self._scene_objects.append(self._next_button)

        self._close_button = Button(_('Close'), self._return_to_main_menu)
        self._close_button.view.set_xy(
            self.screen.get_width() - self._close_button.view.width - 50,
            20
        )
        self._scene_objects.append(self._close_button)

    def _go_to_previous_part(self):
        if self._current_part_id == 0:
            self._return_to_main_menu()
        else:
            self._scene_objects.remove(self._previous_button)
            self._scene_objects.remove(self._next_button)
            self._scene_objects.remove(self._parts[self._current_part_id])

            self._current_part_id -= 1
            self._parts[self._current_part_id].initial_time = self.current_time

            self._scene_objects.append(self._parts[self._current_part_id])
            self._scene_objects.append(self._previous_button)
            self._scene_objects.append(self._next_button)

    def _go_to_next_part(self):
        if self._current_part_id == len(self._parts) - 1:
            self._return_to_main_menu()
        else:
            self._scene_objects.remove(self._previous_button)
            self._scene_objects.remove(self._next_button)
            self._scene_objects.remove(self._parts[self._current_part_id])

            self._current_part_id += 1
            self._parts[self._current_part_id].initial_time = self.current_time

            self._scene_objects.append(self._parts[self._current_part_id])
            self._scene_objects.append(self._previous_button)
            self._scene_objects.append(self._next_button)

    def _return_to_main_menu(self):
        self.scene_manager.start_scene('main_menu')

    def update(self, current_time, events):
        for scene_object in self._scene_objects:
            scene_object.update(current_time, events)
