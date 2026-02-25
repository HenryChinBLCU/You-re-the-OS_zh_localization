import os
import sys
from os import path


def _get_base_path():
    """
    获取资源文件的基础路径。
    在PyInstaller打包后的环境中，使用sys._MEIPASS。
    在开发环境中，使用项目根目录。
    """
    if getattr(sys, 'frozen', False):
        # PyInstaller打包后的环境
        base_path = sys._MEIPASS
    else:
        # 开发环境：从当前文件位置推导项目根目录
        # 当前文件在 src/utils/resource_paths.py
        # 项目根目录在 src 的上一级
        base_path = path.dirname(path.dirname(path.dirname(path.abspath(__file__))))
    return base_path


def get_assets_dir():
    """获取assets目录的绝对路径"""
    base_path = _get_base_path()
    # 在打包环境中，assets目录在base_path下
    # 在开发环境中，assets目录在src/assets下
    if getattr(sys, 'frozen', False):
        assets_dir = path.join(base_path, 'assets')
    else:
        assets_dir = path.join(base_path, 'src', 'assets')
    
    # 如果找不到，尝试备用路径
    if not path.exists(assets_dir):
        # 尝试直接在base_path下查找
        assets_dir = path.join(base_path, 'assets')
    
    return assets_dir


def get_locale_dir():
    """获取locale目录的绝对路径"""
    base_path = _get_base_path()
    # 在打包环境中，locale目录在base_path下
    # 在开发环境中，locale目录在项目根目录下
    if getattr(sys, 'frozen', False):
        locale_dir = path.join(base_path, 'locale')
    else:
        locale_dir = path.join(base_path, 'locale')
    
    return locale_dir
