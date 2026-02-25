"""
PyInstaller打包脚本
用于将游戏打包成exe可执行文件
"""
import subprocess
import sys
import os
from pathlib import Path

def main():
    # 获取项目根目录
    project_root = Path(__file__).parent.absolute()
    src_dir = project_root / 'src'
    dist_dir = project_root / 'dist'
    build_dir = project_root / 'build'
    
    # 清理旧的构建文件
    if dist_dir.exists():
        print(f"清理旧的dist目录...")
        import shutil
        shutil.rmtree(dist_dir, ignore_errors=True)
    if build_dir.exists():
        print(f"清理旧的build目录...")
        import shutil
        shutil.rmtree(build_dir, ignore_errors=True)
    
    # 构建PyInstaller命令
    main_script = src_dir / 'main.py'
    
    # 准备数据文件参数
    # Windows格式：--add-data "源路径;目标路径"
    # 注意：在Windows上使用分号(;)作为分隔符
    data_files = [
        f"{src_dir / 'assets'};assets",  # 包含所有assets资源（en和zh）
        f"{project_root / 'locale'};locale",  # 包含翻译文件
    ]
    
    command = [
        'pyinstaller',
        '--name', 'youre-the-os',
        '--onefile',  # 打包成单个exe文件
        '--windowed',  # 无控制台窗口（适合游戏）
        '--distpath', str(dist_dir),
        '--workpath', str(build_dir),
        '--specpath', str(project_root),
    ]
    
    # 添加数据文件
    for data in data_files:
        command.extend(['--add-data', data])
    
    # 添加主脚本
    command.append(str(main_script))
    
    print("开始打包...")
    print(f"命令: {' '.join(command)}")
    
    # 运行PyInstaller
    result = subprocess.run(command, cwd=project_root)
    
    if result.returncode == 0:
        print(f"\n打包成功！")
        print(f"可执行文件位置: {dist_dir / 'youre-the-os.exe'}")
    else:
        print(f"\n打包失败，退出码: {result.returncode}")
        sys.exit(1)

if __name__ == '__main__':
    main()

