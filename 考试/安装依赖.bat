@echo off
chcp 65001
echo ======================================
echo 出租汽车从业资格考试题库OCR识别工具
echo 安装依赖脚本
echo ======================================
echo.

echo 正在安装Python依赖...
pip install pillow pytesseract

echo.
echo ======================================
echo 安装完成！
echo ======================================
echo.
echo 使用前请确保：
echo 1. 已安装Tesseract OCR（下载地址：https://github.com/UB-Mannheim/tesseract/wiki）
echo 2. 已将Tesseract添加到系统PATH环境变量
echo 3. 已下载中文语言包（chi_sim）
echo.
echo 运行方法：
echo python ocr_extract.py
echo.
pause
