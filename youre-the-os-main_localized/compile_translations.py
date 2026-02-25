#!/usr/bin/env python3
"""
编译所有翻译文件为.mo格式
"""
import os
import subprocess
import sys

# 获取项目根目录
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
LOCALE_DIR = os.path.join(PROJECT_ROOT, 'locale')

# 检查是否有msgfmt命令可用
try:
    subprocess.run(['msgfmt', '--version'], check=True, capture_output=True)
    HAS_MSGFMT = True
except (FileNotFoundError, subprocess.CalledProcessError):
    HAS_MSGFMT = False
    print("未找到msgfmt命令，将使用Python的gettext模块来编译翻译")

# 使用Python的gettext模块编译翻译
if not HAS_MSGFMT:
    from babel.messages.pofile import read_po
    from babel.messages.mofile import write_mo
    
    # 编译所有语言的翻译文件
    for lang in os.listdir(LOCALE_DIR):
        lang_dir = os.path.join(LOCALE_DIR, lang)
        if not os.path.isdir(lang_dir):
            continue
        
        lc_messages_dir = os.path.join(lang_dir, 'LC_MESSAGES')
        if not os.path.isdir(lc_messages_dir):
            continue
        
        po_file = os.path.join(lc_messages_dir, 'messages.po')
        mo_file = os.path.join(lc_messages_dir, 'messages.mo')
        
        if os.path.exists(po_file):
            print(f"编译 {po_file} 到 {mo_file}")
            with open(po_file, 'rb') as f:
                catalog = read_po(f)
            
            with open(mo_file, 'wb') as f:
                write_mo(f, catalog)
            
            print(f"{lang} 翻译编译成功")
else:
    # 使用msgfmt命令编译翻译
    for lang in os.listdir(LOCALE_DIR):
        lang_dir = os.path.join(LOCALE_DIR, lang)
        if not os.path.isdir(lang_dir):
            continue
        
        lc_messages_dir = os.path.join(lang_dir, 'LC_MESSAGES')
        if not os.path.isdir(lc_messages_dir):
            continue
        
        po_file = os.path.join(lc_messages_dir, 'messages.po')
        mo_file = os.path.join(lc_messages_dir, 'messages.mo')
        
        if os.path.exists(po_file):
            print(f"编译 {po_file} 到 {mo_file}")
            subprocess.run(['msgfmt', po_file, '-o', mo_file], check=True, cwd=lc_messages_dir)
            print(f"{lang} 翻译编译成功")

print("所有翻译编译完成")
