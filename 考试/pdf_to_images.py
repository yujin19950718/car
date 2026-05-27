#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PDF转图片工具
将PDF文件的每一页转换为单独的图片
"""

import os
import sys

def pdf_to_images():
    """
    使用PyMuPDF (fitz) 将PDF转换为图片
    """
    try:
        import fitz  # PyMuPDF
    except ImportError:
        print("错误：未安装PyMuPDF库")
        print("请运行：pip install PyMuPDF")
        print()
        print("或者使用备用方案：")
        print("1. 安装pdf2image: pip install pdf2image")
        print("2. 安装poppler（Windows需要）")
        return False
    
    pdf_file = '附件2：出租汽车从业资格全国公共科目考试题库.pdf'
    output_dir = 'pdf_images'
    
    if not os.path.exists(pdf_file):
        print(f"错误：找不到文件 {pdf_file}")
        return False
    
    print("=" * 50)
    print("PDF转图片工具")
    print("=" * 50)
    print()
    
    # 创建输出目录
    if os.path.exists(output_dir):
        import shutil
        shutil.rmtree(output_dir)
    os.makedirs(output_dir)
    
    print(f"正在打开PDF: {pdf_file}")
    
    # 打开PDF
    pdf_document = fitz.open(pdf_file)
    total_pages = len(pdf_document)
    
    print(f"PDF共 {total_pages} 页")
    print(f"正在转换为图片...")
    print()
    
    # 转换每一页
    for page_num in range(total_pages):
        page = pdf_document[page_num]
        
        # 设置缩放比例，提高清晰度
        zoom = 2  # 2倍缩放，图片更清晰
        mat = fitz.Matrix(zoom, zoom)
        
        # 渲染页面为图片
        pix = page.get_pixmap(matrix=mat)
        
        # 保存图片
        output_file = os.path.join(output_dir, f"page_{page_num+1:03d}.png")
        pix.save(output_file)
        
        file_size = os.path.getsize(output_file) / 1024  # KB
        print(f"✓ 第 {page_num+1}/{total_pages} 页 → {output_file} ({file_size:.1f} KB)")
    
    pdf_document.close()
    
    print()
    print("=" * 50)
    print("✅ 转换完成！")
    print("=" * 50)
    print()
    print(f"输出目录: {output_dir}")
    print(f"共生成 {total_pages} 张图片")
    print()
    print("现在可以：")
    print("1. 查看图片确认清晰度")
    print("2. 发给我进行OCR识别")
    print("3. 或使用其他OCR工具识别")
    
    return True

def pdf_to_images_backup():
    """
    备用方案：使用pdf2image
    """
    try:
        from pdf2image import convert_from_path
    except ImportError:
        print("错误：未安装pdf2image库")
        print("请运行：pip install pdf2image")
        return False
    
    pdf_file = '附件2：出租汽车从业资格全国公共科目考试题库.pdf'
    output_dir = 'pdf_images'
    
    if not os.path.exists(pdf_file):
        print(f"错误：找不到文件 {pdf_file}")
        return False
    
    print("=" * 50)
    print("PDF转图片工具（备用方案）")
    print("=" * 50)
    print()
    
    # 创建输出目录
    if os.path.exists(output_dir):
        import shutil
        shutil.rmtree(output_dir)
    os.makedirs(output_dir)
    
    print(f"正在转换PDF: {pdf_file}")
    print("这可能需要几分钟，请耐心等待...")
    print()
    
    try:
        # 转换PDF为图片
        images = convert_from_path(
            pdf_file,
            dpi=200,  # 分辨率
            fmt='png'
        )
        
        total_pages = len(images)
        print(f"PDF共 {total_pages} 页")
        print()
        
        # 保存每一页
        for i, image in enumerate(images, 1):
            output_file = os.path.join(output_dir, f"page_{i:03d}.png")
            image.save(output_file, 'PNG')
            
            file_size = os.path.getsize(output_file) / 1024  # KB
            print(f"✓ 第 {i}/{total_pages} 页 → {output_file} ({file_size:.1f} KB)")
        
        print()
        print("=" * 50)
        print("✅ 转换完成！")
        print("=" * 50)
        print()
        print(f"输出目录: {output_dir}")
        print(f"共生成 {total_pages} 张图片")
        
        return True
        
    except Exception as e:
        print(f"错误：{e}")
        print()
        print("可能原因：")
        print("1. Windows用户需要安装poppler")
        print("   下载地址：https://github.com/oschwartz10612/poppler-windows/releases/")
        print("2. 安装后添加到系统PATH环境变量")
        return False

def main():
    print("=" * 50)
    print("PDF转图片工具")
    print("=" * 50)
    print()
    
    # 先尝试使用PyMuPDF（更简单，无需额外依赖）
    if pdf_to_images():
        return
    
    print()
    print("主方案失败，尝试备用方案...")
    print()
    
    # 备用方案
    pdf_to_images_backup()
    
    print()
    input("按回车键退出...")

if __name__ == '__main__':
    main()
