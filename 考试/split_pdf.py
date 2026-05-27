#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PDF分割工具
将大PDF文件分割成多个小文件，便于OCR识别
"""

import os
import sys

def split_pdf_simple():
    """
    使用PyPDF2分割PDF
    """
    try:
        from PyPDF2 import PdfReader, PdfWriter
    except ImportError:
        print("错误：未安装PyPDF2库")
        print("请运行：pip install PyPDF2")
        return
    
    pdf_file = '附件2：出租汽车从业资格全国公共科目考试题库.pdf'
    output_dir = '分割后的PDF'
    pages_per_file = 10
    
    if not os.path.exists(pdf_file):
        print(f"错误：找不到文件 {pdf_file}")
        return
    
    print("=" * 50)
    print("PDF分割工具")
    print("=" * 50)
    print()
    
    # 创建输出目录
    if os.path.exists(output_dir):
        import shutil
        shutil.rmtree(output_dir)
    os.makedirs(output_dir)
    
    print(f"正在读取PDF: {pdf_file}")
    
    # 读取PDF
    reader = PdfReader(pdf_file)
    total_pages = len(reader.pages)
    
    print(f"PDF共 {total_pages} 页")
    print()
    
    # 计算分割数量
    num_files = (total_pages + pages_per_file - 1) // pages_per_file
    print(f"将分割成 {num_files} 个文件")
    print(f"每文件约 {pages_per_file} 页")
    print()
    
    # 逐段分割
    for i in range(num_files):
        start_page = i * pages_per_file
        end_page = min((i + 1) * pages_per_file, total_pages)
        
        writer = PdfWriter()
        
        # 添加页面
        for page_num in range(start_page, end_page):
            writer.add_page(reader.pages[page_num])
        
        # 保存文件
        output_file = os.path.join(output_dir, 
            f"全国公共科目_第{i+1}部分(第{start_page+1}-{end_page}页).pdf")
        
        with open(output_file, 'wb') as output_pdf:
            writer.write(output_pdf)
        
        file_size = os.path.getsize(output_file) / (1024 * 1024)  # MB
        print(f"✓ 已创建: 第{i+1}部分 (第{start_page+1}-{end_page}页) - {file_size:.2f} MB")
    
    print()
    print("=" * 50)
    print("✅ 分割完成！")
    print("=" * 50)
    print()
    print(f"输出目录: {output_dir}")
    print(f"共生成 {num_files} 个PDF文件")
    print()
    print("现在可以将这些小PDF文件上传到在线OCR网站识别：")
    print("- https://www.onlineocr.net/")
    print("- https://www.ilovepdf.com/pdf_to_excel")
    print()

def extract_text_from_pdf():
    """
    尝试直接从PDF提取文本（如果PDF是文本格式）
    """
    try:
        from PyPDF2 import PdfReader
    except ImportError:
        print("错误：未安装PyPDF2库")
        return
    
    pdf_file = '附件2：出租汽车从业资格全国公共科目考试题库.pdf'
    
    if not os.path.exists(pdf_file):
        print(f"错误：找不到文件 {pdf_file}")
        return
    
    print(f"正在尝试提取文本: {pdf_file}")
    print()
    
    reader = PdfReader(pdf_file)
    total_pages = len(reader.pages)
    
    print(f"PDF共 {total_pages} 页")
    print()
    
    # 尝试提取前几页文本
    sample_text = ""
    for i in range(min(3, total_pages)):
        try:
            page = reader.pages[i]
            text = page.extract_text()
            if text and text.strip():
                sample_text += f"\n===== 第{i+1}页 =====\n{text[:500]}\n"
        except Exception as e:
            print(f"第{i+1}页提取失败: {e}")
    
    if sample_text:
        print("✓ PDF包含可提取的文本！")
        print()
        print("文本预览（前3页）：")
        print(sample_text)
        print()
        
        # 询问是否提取全部文本
        response = input("是否提取全部文本保存为txt文件？(y/n): ").strip().lower()
        if response == 'y':
            output_file = '全国公共科目_提取的文本.txt'
            with open(output_file, 'w', encoding='utf-8') as f:
                for i in range(total_pages):
                    try:
                        page = reader.pages[i]
                        text = page.extract_text()
                        if text:
                            f.write(f"\n===== 第{i+1}页 =====\n")
                            f.write(text)
                            f.write("\n")
                    except:
                        pass
            print(f"\n✅ 文本已保存到: {output_file}")
    else:
        print("❌ PDF是图片格式，无法直接提取文本")
        print("需要使用OCR识别")
        print()
        print("建议：")
        print("1. 使用上面的分割功能分割PDF")
        print("2. 上传到在线OCR网站识别")

def main():
    print("=" * 50)
    print("PDF处理工具")
    print("=" * 50)
    print()
    print("请选择操作：")
    print("1. 分割PDF为多个小文件（每10页一个）")
    print("2. 尝试直接提取PDF文本")
    print()
    
    choice = input("请输入选项 (1 或 2): ").strip()
    
    if choice == '1':
        split_pdf_simple()
    elif choice == '2':
        extract_text_from_pdf()
    else:
        print("无效选项")
    
    print()
    input("按回车键退出...")

if __name__ == '__main__':
    main()
