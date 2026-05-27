@echo off
chcp 65001
echo ======================================
echo PDF转图片工具
echo ======================================
echo.

echo 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误：未安装Python
    echo 请访问 https://www.python.org/downloads/ 下载安装
    echo 安装时记得勾选 "Add Python to PATH"
    pause
    exit /b
)

echo Python已安装
echo.

echo 检查PyMuPDF库...
python -c "import fitz" >nul 2>&1
if errorlevel 1 (
    echo 正在安装PyMuPDF库...
    pip install PyMuPDF
    if errorlevel 1 (
        echo 安装失败，请手动运行：pip install PyMuPDF
        pause
        exit /b
    )
)

echo PyMuPDF已安装
echo.

echo 开始转换PDF...
echo.

python pdf_to_images.py

echo.
echo ======================================
pause
