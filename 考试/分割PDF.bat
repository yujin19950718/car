@echo off
chcp 65001
echo ======================================
echo PDF分割工具
echo ======================================
echo.

set "pdf_file=附件2：出租汽车从业资格全国公共科目考试题库.pdf"
set "output_dir=分割后的PDF"

if not exist "%pdf_file%" (
    echo 错误：找不到文件 %pdf_file%
    pause
    exit /b
)

echo 正在分割PDF...
echo.

:: 创建输出目录
if exist "%output_dir%" rmdir /s /q "%output_dir%"
mkdir "%output_dir%"

:: 使用PowerShell分割PDF
echo 使用PowerShell处理中...

powershell -ExecutionPolicy Bypass -Command "
    $pdfPath = '%pdf_file%';
    $outputDir = '%output_dir%';
    $pagesPerFile = 10;
    
    try {
        Add-Type -Path 'C:\Program Files\Common Files\Microsoft Shared\Web Server Extensions\15\ISAPI\Microsoft.SharePoint.Client.dll' -ErrorAction SilentlyContinue;
        
        $word = New-Object -ComObject Word.Application;
        $word.Visible = $false;
        $doc = $word.Documents.Open($pdfPath);
        $totalPages = $doc.Content.ComputeStatistics(2);  # 2 = wdStatisticPages
        
        Write-Host \"PDF共 $totalPages 页\";
        
        $numFiles = [Math]::Ceiling($totalPages / $pagesPerFile);
        Write-Host \"将分割成 $numFiles 个文件，每文件约 $pagesPerFile 页\";
        
        for ($i = 0; $i -lt $numFiles; $i++) {
            $startPage = $i * $pagesPerFile + 1;
            $endPage = [Math]::Min(($i + 1) * $pagesPerFile, $totalPages);
            $outputFile = Join-Path $outputDir \"全国公共科目_第$($i+1)部分(第$startPage-$endPage页).pdf\";
            
            $doc.ExportAsFixedFormat($outputFile, 17, $false, 0, 1, $startPage, $endPage);  # 17 = wdExportFormatPDF
            Write-Host \"✓ 已创建: 第$($i+1)部分 (第$startPage-$endPage页)\";
        }
        
        $doc.Close();
        $word.Quit();
        
        Write-Host \"\";
        Write-Host \"✅ 分割完成！\";
        Write-Host \"输出目录: $outputDir\";
    } catch {
        Write-Host \"错误: $_\";
        Write-Host \"尝试使用备用方案...\";
    }
"

:: 如果上面的方法失败，使用备用方案
echo.
echo 如果上面的方法没有成功，请使用备用方案：
echo.
echo 备用方案1：使用在线PDF分割工具
echo   - https://www.ilovepdf.com/split_pdf
echo   - https://smallpdf.com/cn/split-pdf
echo   - 上传PDF，选择按页数分割（每10页一个文件）
echo.
echo 备用方案2：使用我提供的Python脚本
echo   - 运行 split_pdf.py（需要安装PyPDF2）
echo.

echo ======================================
pause
