import gettext
import locale
import os
from os import path

from utils.resource_paths import get_locale_dir

# 尝试设置 locale，尽量保证中文环境下显示正常
try:
    locale.setlocale(locale.LC_ALL, 'zh_CN.UTF-8')
except Exception:  # noqa: BLE001
    try:
        locale.setlocale(locale.LC_ALL, '')
    except Exception:  # noqa: BLE001
        print("警告: 无法设置locale，但将继续运行")


# 默认语言：中文
current_language = "zh"
os.environ['YOU_ARE_OS_LANG'] = current_language

# 一些关键 UI 文本的硬编码中文翻译（用于没有 .mo 文件时兜底）
_FALLBACK_TRANSLATIONS_ZH = {
    'Play': '开始游戏',
    'How to Play': '游戏教程',
    'Hotkeys': '快捷键',
    'About': '关于',
    'Custom': '自定义',
    'Difficulty: ': '难度: ',
    "You're the OS!": '你是操作系统！',
    'NORMAL': '普通',
    'YOU GOT REBOOTED!': '你被重启了！',
    'Language': '语言',
    'Chinese font: Zpix (最像素) by SolidZORO': '中文字体：Zpix（最像素），作者 SolidZORO',
    '(see license & pricing at https://github.com/SolidZORO/zpix-pixel-font)': '（授权与价格信息见 https://github.com/SolidZORO/zpix-pixel-font）',
}

_locale_dir = get_locale_dir()
print(f"使用的locale目录: {_locale_dir}")


def _install_with_fallback_zh():
    """为中文安装 gettext，并在缺失条目时使用硬编码翻译兜底。"""
    print("使用硬编码翻译字典作为中文后备")
    original_gettext = gettext.gettext

    def custom_translate(msg: str) -> str:
        result = original_gettext(msg)
        if result == msg and msg in _FALLBACK_TRANSLATIONS_ZH:
            return _FALLBACK_TRANSLATIONS_ZH[msg]
        return result

    # 只替换gettext函数，不重新安装，避免覆盖已加载的翻译
    gettext.gettext = custom_translate


def _ensure_global_underscore():
    """确保内置的 `_` 翻译函数始终可用。"""
    try:
        if '_' not in globals():
            import builtins  # noqa: WPS433

            if hasattr(builtins, '_'):
                globals()['_'] = builtins._
            else:
                def _(msg: str) -> str:  # noqa: N802
                    return _FALLBACK_TRANSLATIONS_ZH.get(msg, msg)

                builtins._ = _
                globals()['_'] = _
    except Exception as exc:  # noqa: BLE001
        print(f"确保_函数可用时出错: {exc}")

        def _(msg: str) -> str:  # noqa: N802
            return _FALLBACK_TRANSLATIONS_ZH.get(msg, msg)

        globals()['_'] = _


def set_language(lang: str):
    """
    设置当前语言并安装对应翻译。

    :param lang: 'en' 或 'zh'
    """
    global current_language  # noqa: PLW0603

    lang = (lang or '').lower()
    if lang not in ('en', 'zh'):
        lang = 'en'

    current_language = lang
    os.environ['YOU_ARE_OS_LANG'] = lang

    try:
        if path.exists(path.join(_locale_dir, lang, 'LC_MESSAGES', 'messages.mo')):
            print(f"找到 {lang} 翻译文件，尝试加载...")
            translation = gettext.translation(
                'messages',
                localedir=_locale_dir,
                languages=[lang],
            )
            translation.install()
            print(f"{lang} 翻译加载成功")
        else:
            print(f"警告: 未找到 {lang} 翻译文件，将使用兜底方案")
            if lang == 'zh':
                _install_with_fallback_zh()
            else:
                # 英文默认直接返回原文
                gettext.install('messages')
    except Exception as exc:  # noqa: BLE001
        print(f"翻译加载失败 ({lang}): {exc}")
        if lang == 'zh':
            _install_with_fallback_zh()
        else:
            gettext.install('messages')
    
    # 无论是否找到翻译文件，都为中文应用兜底机制
    if lang == 'zh':
        _install_with_fallback_zh()

    _ensure_global_underscore()


def toggle_language() -> str:
    """
    在中英文之间切换语言，并返回切换后的语言代码。

    :return: 'en' 或 'zh'
    """
    next_lang = 'en' if current_language == 'zh' else 'zh'
    set_language(next_lang)
    return next_lang


# 模块导入时初始化一次（默认中文）
set_language(current_language)





