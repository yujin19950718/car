@echo off
chcp 65001
echo ======================================
echo Word文档图片提取工具
echo ======================================
echo.

set "docx_file=附件2：出租汽车从业资格全国公共科目考试题库.docx"
set "output_dir=提取的图片"

if not exist "%docx_file%" (
    echo 错误：找不到文件 %docx_file%
    pause
    exit /b
)

echo 正在提取图片...
echo.

:: 创建输出目录
if exist "%output_dir%" rmdir /s /q "%output_dir%"
mkdir "%output_dir%"

:: 创建临时目录
set "temp_dir=temp_extract_%random%"
mkdir "%temp_dir%"

:: 解压docx文件
echo 解压文档中...
powershell -Command "Expand-Archive -Path '%docx_file%' -DestinationPath '%temp_dir%' -Force"

:: 复制图片
echo 复制图片中...
set "media_dir=%temp_dir%\word\media"
set "count=0"

for %%f in ("%media_dir%\*.jpeg" "%media_dir%\*.jpg" "%media_dir%\*.png") do (
    if exist "%%f" (
        set /a count+=1
        copy "%%f" "%output_dir%\page_!count!.jpg" >nul
        echo 已提取第 !count! 页
    )
)

:: 清理临时目录
rmdir /s /q "%temp_dir%"

echo.
echo ======================================
echo 提取完成！
echo ======================================
echo.
echo 共提取 %count% 张图片
echo 输出目录: %output_dir%
echo.
echo 建议：
echo 1. 每5-10张图片打包成zip文件
echo 2. 上传到在线OCR网站识别
echo 3. 或使用微信/QQ的OCR功能识别
echo.
pause
