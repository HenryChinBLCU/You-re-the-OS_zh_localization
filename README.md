# You're the OS!

You're the OS! 是一个像素风格的操作系统模拟游戏，玩家需要像操作系统一样管理CPU资源、内存页面和进程，以保持系统稳定运行。

## 项目结构

```
├── src/                    # 源代码目录
│   ├── config/            # 配置文件
│   ├── engine/            # 游戏引擎核心
│   ├── scenes/            # 游戏场景
│   ├── scene_objects/     # 场景对象
│   ├── tests/             # 测试文件
│   ├── utils/             # 工具函数
│   ├── assets/            # 游戏资源（图片、音频等）
│   ├── main.py            # 游戏主入口
│   ├── game_info.py       # 游戏基本信息
│   ├── i18n.py            # 国际化支持
│   └── window_size.py     # 窗口大小配置
├── locale/                # 本地化翻译文件
│   ├── en/                # 英文翻译
│   │   └── LC_MESSAGES/
│   └── zh/                # 中文翻译
│       └── LC_MESSAGES/
├── Pipfile                # pipenv依赖配置
├── Pipfile.lock           # 依赖锁定文件
├── build-exe.bat          # Windows打包脚本
├── build-exe.py           # PyInstaller打包配置
├── favicon.png            # 游戏图标
└── README.md              # 项目说明文档
```

### 主要模块说明

- **src/main.py**: 游戏主入口，初始化游戏管理器、场景和资源
- **src/engine/**: 游戏引擎核心，包含场景管理、事件处理和窗口配置
- **src/scenes/**: 游戏场景，包括主菜单、游戏界面和游戏结束画面
- **src/scene_objects/**: 场景中的UI元素，如按钮、对话框和游戏组件
- **src/config/**: 游戏配置，包括难度级别和关卡设置
- **src/utils/resource_paths.py**: 资源路径管理，支持开发和打包环境
- **src/i18n.py**: 国际化支持，实现中英文切换功能

## 依赖和库

### 桌面版（Python）

- **Python 3.13**: 游戏开发和运行环境
- **pipenv**: Python依赖管理工具
- **pygame 2.6.1**: 游戏开发库，处理图形、音频和输入
- **gettext**: 国际化支持库
- **locale**: 本地化支持库

### 网页版（浏览器）

- **HTML5**: 网页结构
- **JavaScript**: 游戏逻辑
- **WebAssembly**: Python代码编译后的运行环境

## 运行游戏

### 桌面版

1. 确保已安装 Python 3.13 和 pipenv

2. 安装依赖：

```bash
pipenv install
```

3. 运行游戏：

```bash
pipenv run python src/main.py
```

### 网页版

```bash
pipenv run python -m http.server 8000
```

然后在浏览器中访问 `http://localhost:8000/wasm/index.html`

### 沙盒模式

```bash
pipenv run python -m src.scenes.stage
```

## 中文本地化过程

1. **翻译文件生成**：使用gettext工具从源代码中提取需要翻译的字符串，生成.po文件

2. **中文翻译**：将.po文件中的英文字符串翻译成中文

3. **编译翻译**：将翻译完成的.po文件编译成.mo二进制文件，存储在`locale/zh/LC_MESSAGES/`目录

4. **代码实现**：
   - 在`i18n.py`中设置默认语言为中文
   - 实现语言切换功能
   - 提供硬编码的中文翻译作为兜底方案

5. **字体支持**：使用Zpix（最像素）中文字体，确保中文显示正常

6. **测试验证**：在游戏中测试所有中文界面元素和翻译内容

## 构建和打包

### 打包为可执行文件（Windows）

You're the OS! 可以打包为独立的Windows可执行文件(EXE)，无需安装Python即可运行。

#### 生成EXE文件

1. 使用提供的打包脚本：

```bash
.uild-exe.bat
```

2. 或直接使用PyInstaller命令：

```bash
pipenv run pyinstaller --name "youre-the-os" --windowed --add-data "src/assets;assets" --add-data "locale;locale" --add-data "favicon.png;." --icon "favicon.png" --clean src/main.py
```

#### EXE文件的使用

- 打包完成后，EXE文件将位于 `dist\youre-the-os\youre-the-os.exe`
- 直接双击EXE文件即可运行游戏
- 游戏会自动加载所需的资源文件和中文本地化支持

#### EXE版本特点

- **独立运行**：无需安装Python或任何依赖
- **包含所有资源**：内置assets和locale目录，支持中英文切换
- **窗口化运行**：使用`--windowed`模式打包，无命令行窗口
- **便携性**：可以将整个`dist\youre-the-os`文件夹复制到其他Windows电脑上运行

#### EXE目录结构

```
dist\youre-the-os\
├── youre-the-os.exe      # 主可执行文件
├── assets/              # 游戏资源文件
│   ├── en/              # 英文资源
│   └── zh/              # 中文资源
├── locale/              # 本地化翻译文件
│   ├── en/              # 英文翻译
│   └── zh/              # 中文翻译
├── _internal/           # PyInstaller运行时文件
└── favicon.png          # 游戏图标
```

## 代码检查和测试

### 代码检查

```bash
pipenv run pylint src/
```

### 运行测试

```bash
pipenv run pytest
```

## 许可证

本项目采用 GPLv3 许可证。

### 资产授权

- **音乐**: [8-Bit Adventure](https://opengameart.org/content/8-bit-adventure) by [Kevin MacLeod](https://incompetech.com/), 采用 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) 许可证
- **音效**: 来自 [OpenGameArt.org](https://opengameart.org/) 的各种CC0音效
- **中文字体**: Zpix (最像素) by SolidZORO，采用 [自定义许可证](https://github.com/SolidZORO/zpix-pixel-font)

## 版本信息

当前版本：1.10.0
版权所有：2023-2025

## 使用说明

1. 启动游戏后，可以选择难度级别：普通（NORMAL）或自定义（CUSTOM）
2. 在游戏中，使用鼠标点击或快捷键管理进程和内存
3. 保持CPU使用率和内存使用率在合理范围内，避免系统重启
4. 可以通过菜单切换语言（中文/英文）
5. 游戏支持暂停和重新开始


---

享受游戏！🎉
