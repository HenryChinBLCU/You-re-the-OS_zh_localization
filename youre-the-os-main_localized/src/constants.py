ONE_SECOND = 1000
ONE_MINUTE = 60 * ONE_SECOND

FRAMERATE = 60

MAX_PROCESSES = 42

LAST_ALIVE_STARVATION_LEVEL = 5
DEAD_STARVATION_LEVEL = 6

MIN_CPU_COUNT = 1
MAX_CPU_COUNT = 16
MIN_PROCESSES_AT_STARTUP = 1
MAX_PROCESSES_AT_STARTUP = 42
MIN_RAM_ROWS = 1
MAX_RAM_ROWS = 11
PAGES_PER_ROW = 16

MAX_PAGES_PER_PROCESS = 4

SWAP_DELAY_NAMES_TO_MS = {
    # 这些名字会在 UI 中展示为选项值，同步加入 gettext 词条
    'None': 0,
    'Low': 100,
    'Medium': 250,
    'High': 500,
    'Higher': 1000,
}

SWAP_DELAY_MS_TO_NAMES = {value: key for key, value in SWAP_DELAY_NAMES_TO_MS.items()}

SWAP_DELAY_NAMES = list(SWAP_DELAY_NAMES_TO_MS.keys())

# 显式标记交换延迟名称，方便 gettext 抽取
if False:  # pragma: no cover
    from gettext import gettext as _  # noqa: WPS433,F401

    _("None")
    _("Low")
    _("Medium")
    _("High")
    _("Higher")
