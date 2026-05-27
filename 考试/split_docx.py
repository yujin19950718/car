#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
分割Word文档工具
将大Word文档按页分割成多个小文件，便于OCR识别
"""

import zipfile
import os
import shutil
from PIL import Image
import io

def split_docx_by_pages(docx_path, output_dir, pages_per_file=5):
    """
    将Word文档按页分割成多个小文件
    
    参数:
        docx_path: 原始Word文件路径
        output_dir: 输出目录
        pages_per_file: 每个小文件包含的页数（默认5页）
    """
    
    print(f"正在处理文件: {docx_path}")
    print(f"每{pages_per_file}页分割成一个文件")
    
    # 创建输出目录
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)
    os.makedirs(output_dir)
    
    # 解压原始docx
    temp_dir = 'temp_split_docx'
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
    
    with zipfile.ZipFile(docx_path, 'r') as zip_ref:
        zip_ref.extractall(temp_dir)
    
    # 获取所有图片（按页排序）
    media_dir = os.path.join(temp_dir, 'word', 'media')
    if not os.path.exists(media_dir):
        print("错误：未找到图片目录")
        return
    
    # 获取所有图片并排序
    images = []
    for filename in sorted(os.listdir(media_dir)):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            images.append(filename)
    
    total_pages = len(images)
    print(f"共找到 {total_pages} 页")
    
    # 计算需要分成多少个文件
    num_files = (total_pages + pages_per_file - 1) // pages_per_file
    print(f"将分割成 {num_files} 个小文件")
    
    # 逐页处理
    for file_idx in range(num_files):
        start_page = file_idx * pages_per_file
        end_page = min((file_idx + 1) * pages_per_file, total_pages)
        
        # 创建新的docx文件
        new_docx_name = f"全国公共科目_第{file_idx+1}部分(第{start_page+1}-{end_page}页).docx"
        new_docx_path = os.path.join(output_dir, new_docx_name)
        
        # 复制临时目录
        new_temp_dir = f'temp_new_docx_{file_idx}'
        if os.path.exists(new_temp_dir):
            shutil.rmtree(new_temp_dir)
        shutil.copytree(temp_dir, new_temp_dir)
        
        # 删除不需要的图片
        new_media_dir = os.path.join(new_temp_dir, 'word', 'media')
        for i, img_name in enumerate(images):
            if i < start_page or i >= end_page:
                img_path = os.path.join(new_media_dir, img_name)
                if os.path.exists(img_path):
                    os.remove(img_path)
        
        # 重新打包成docx
        with zipfile.ZipFile(new_docx_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(new_temp_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, new_temp_dir)
                    zipf.write(file_path, arcname)
        
        # 清理临时目录
        shutil.rmtree(new_temp_dir)
        
        # 显示文件大小
        file_size = os.path.getsize(new_docx_path) / (1024 * 1024)  # MB
        print(f"✓ 已创建: {new_docx_name} ({file_size:.2f} MB)")
    
    # 清理原始临时目录
    shutil.rmtree(temp_dir)
    
    print(f"\n✅ 分割完成！")
    print(f"输出目录: {output_dir}")
    print(f"共生成 {num_files} 个小文件")
    print(f"每个文件约 {pages_per_file} 页")
    print(f"\n现在可以将这些小文件上传到在线OCR网站进行识别")

def extract_images_only(docx_path, output_dir):
    """
    只提取图片，不保留Word格式
    这样可以直接对图片进行OCR
    """
    
    print(f"正在提取图片: {docx_path}")
    
    # 创建输出目录
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)
    os.makedirs(output_dir)
    
    # 解压docx
    temp_dir = 'temp_extract_images'
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
    
    with zipfile.ZipFile(docx_path, 'r') as zip_ref:
        zip_ref.extractall(temp_dir)
    
    # 复制图片
    media_dir = os.path.join(temp_dir, 'word', 'media')
    if not os.path.exists(media_dir):
        print("错误：未找到图片")
        return
    
    image_count = 0
    for filename in sorted(os.listdir(media_dir)):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            src_path = os.path.join(media_dir, filename)
            # 重命名为页码格式，便于识别
            new_name = f"page_{image_count+1:03d}.jpg"
            dst_path = os.path.join(output_dir, new_name)
            
            # 转换并保存为jpg（压缩大小）
            with Image.open(src_path) as img:
                # 转换为RGB（如果是RGBA）
                if img.mode == 'RGBA':
                    img = img.convert('RGB')
                # 压缩图片（宽度最大1200像素）
                max_width = 1200
                if img.width > max_width:
                    ratio = max_width / img.width
                    new_height = int(img.height * ratio)
                    img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
                # 保存，质量85%
                img.save(dst_path, 'JPEG', quality=85, optimize=True)
            
            image_count += 1
            file_size = os.path.getsize(dst_path) / 1024  # KB
            print(f"✓ 提取第 {image_count} 页: {new_name} ({file_size:.1f} KB)")
    
    # 清理临时目录
    shutil.rmtree(temp_dir)
    
    print(f"\n✅ 提取完成！")
    print(f"共提取 {image_count} 张图片")
    print(f"输出目录: {output_dir}")
    print(f"\n建议：")
    print(f"1. 每5-10张图片打包成一个zip文件")
    print(f"2. 上传到在线OCR网站识别")
    print(f"3. 或使用图片OCR工具批量识别")

def main():
    docx_file = '附件2：出租汽车从业资格全国公共科目考试题库.docx'
    
    if not os.path.exists(docx_file):
        print(f"错误：找不到文件 {docx_file}")
        return
    
    print("=" * 50)
    print("Word文档分割工具")
    print("=" * 50)
    print()
    print("请选择操作：")
    print("1. 分割成多个小Word文件（每5页一个，约2-3MB）")
    print("2. 提取为图片（每张图片约100-300KB）")
    print()
    
    choice = input("请输入选项 (1 或 2): ").strip()
    
    if choice == '1':
        output_dir = '分割后的Word文件'
        pages_per_file = 5  # 每5页一个文件
        split_docx_by_pages(docx_file, output_dir, pages_per_file)
    
    elif choice == '2':
        output_dir = '提取的图片'
        extract_images_only(docx_file, output_dir)
    
    else:
        print("无效选项")
        return
    
    print()
    input("按回车键退出...")

if __name__ == '__main__':
    main()
