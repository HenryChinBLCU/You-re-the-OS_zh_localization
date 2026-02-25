@echo off
echo 正在打包游戏为exe文件...
echo 这可能需要几分钟时间，请耐心等待...
echo.

pipenv run pyinstaller youre-the-os.spec --clean --noconfirm

if %ERRORLEVEL% EQU 0 (
    echo.
    echo 打包成功！
    echo 可执行文件位置: dist\youre-the-os.exe
) else (
    echo.
    echo 打包失败，错误代码: %ERRORLEVEL%
    pause
)

