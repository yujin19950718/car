#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
出租汽车从业资格考试题库OCR识别脚本
从Word文档中提取图片并进行OCR识别
"""

import os
import zipfile
import shutil
from PIL import Image
import pytesseract
import xml.etree.ElementTree as ET
import re
import json

def extract_images_from_docx(docx_path, extract_dir):
    """从docx文件中提取图片"""
    print(f"正在解压 {docx_path}...")
    
    # 创建解压目录
    if os.path.exists(extract_dir):
        shutil.rmtree(extract_dir)
    os.makedirs(extract_dir)
    
    # 解压docx文件
    with zipfile.ZipFile(docx_path, 'r') as zip_ref:
        zip_ref.extractall(extract_dir)
    
    # 查找所有图片
    media_dir = os.path.join(extract_dir, 'word', 'media')
    images = []
    
    if os.path.exists(media_dir):
        for filename in sorted(os.listdir(media_dir)):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
                image_path = os.path.join(media_dir, filename)
                images.append(image_path)
                print(f"找到图片: {filename}")
    
    print(f"共找到 {len(images)} 张图片")
    return images

def ocr_image(image_path, lang='chi_sim'):
    """对单张图片进行OCR识别"""
    try:
        # 打开图片
        image = Image.open(image_path)
        
        # 进行OCR识别
        text = pytesseract.image_to_string(image, lang=lang)
        
        return text.strip()
    except Exception as e:
        print(f"识别图片 {image_path} 时出错: {e}")
        return ""

def parse_question(text):
    """解析题目文本，提取题目和答案"""
    questions = []
    
    # 按行分割
    lines = text.split('\n')
    
    current_question = None
    current_answer = None
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # 匹配题号开头的行 (如 "1.", "1、", "1 ")
        question_match = re.match(r'^\d+[\.、\s]+(.+)', line)
        if question_match:
            # 保存上一个题目
            if current_question:
                questions.append({
                    'question': current_question,
                    'answer': current_answer if current_answer else '未知'
                })
            
            current_question = question_match.group(1)
            current_answer = None
        
        # 匹配答案
        if '答案' in line or '正确' in line or '错误' in line:
            if '正确' in line or '对' in line:
                current_answer = '对'
            elif '错误' in line or '错' in line:
                current_answer = '错'
    
    # 保存最后一个题目
    if current_question:
        questions.append({
            'question': current_question,
            'answer': current_answer if current_answer else '未知'
        })
    
    return questions

def save_to_json(questions, output_file):
    """保存为JSON格式"""
    formatted_questions = []
    
    for i, q in enumerate(questions, 1):
        answer_index = 0 if q['answer'] == '对' else 1
        formatted_questions.append({
            'id': i,
            'content': q['question'],
            'options': ['对', '错'],
            'answer': answer_index,
            'analysis': f"正确答案：{q['answer']}"
        })
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(formatted_questions, f, ensure_ascii=False, indent=2)
    
    print(f"已保存 {len(formatted_questions)} 道题目到 {output_file}")

def save_to_js(questions, output_file):
    """保存为JavaScript格式（直接用于应用）"""
    js_content = "// 全国公共科目考试题库 - OCR识别结果\n"
    js_content += "const nationalQuestionsData = [\n"
    
    for i, q in enumerate(questions, 1):
        answer_index = 0 if q['answer'] == '对' else 1
        js_content += f"  {{\n"
        js_content += f"    id: {i},\n"
        js_content += f"    content: \"{q['question'].replace('\"', '\\\"')}\",\n"
        js_content += f"    options: [\"对\", \"错\"],\n"
        js_content += f"    answer: {answer_index},\n"
        js_content += f"    analysis: \"正确答案：{q['answer']}\"\n"
        js_content += f"  }}{',' if i < len(questions) else ''}\n"
    
    js_content += "];\n"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(js_content)
    
    print(f"已保存 {len(questions)} 道题目到 {output_file}")

def main():
    # 配置
    docx_file = '附件2：出租汽车从业资格全国公共科目考试题库.docx'
    extract_dir = 'temp_docx_extract'
    output_json = 'national_questions_ocr.json'
    output_js = 'national_data_new.js'
    
    # 检查文件是否存在
    if not os.path.exists(docx_file):
        print(f"错误：找不到文件 {docx_file}")
        print("请确保Word文件与此脚本在同一目录")
        return
    
    # 检查Tesseract是否安装
    try:
        pytesseract.get_tesseract_version()
    except Exception as e:
        print("错误：Tesseract OCR未安装或未配置")
        print("请安装Tesseract OCR：")
        print("  Windows: https://github.com/UB-Mannheim/tesseract/wiki")
        print("  安装后添加到系统PATH环境变量")
        print("  并安装中文语言包：chi_sim")
        return
    
    # 提取图片
    images = extract_images_from_docx(docx_file, extract_dir)
    
    if not images:
        print("未找到任何图片，请检查Word文件")
        return
    
    # 识别所有图片
    all_questions = []
    
    print("\n开始OCR识别...")
    for i, image_path in enumerate(images, 1):
        print(f"\n识别第 {i}/{len(images)} 张图片...")
        
        text = ocr_image(image_path)
        
        if text:
            print(f"识别结果预览（前100字符）：")
            print(text[:100] + "..." if len(text) > 100 else text)
            
            # 解析题目
            questions = parse_question(text)
            all_questions.extend(questions)
            print(f"从本页提取到 {len(questions)} 道题目")
    
    # 保存结果
    if all_questions:
        print(f"\n✅ 共识别出 {len(all_questions)} 道题目")
        
        # 保存为JSON
        save_to_json(all_questions, output_json)
        
        # 保存为JS文件（直接替换应用中的数据）
        save_to_js(all_questions, output_js)
        
        print(f"\n使用说明：")
        print(f"1. 将 {output_js} 重命名为 national_data.js")
        print(f"2. 替换应用目录中的 national_data.js")
        print(f"3. 刷新应用即可看到新题目")
    else:
        print("\n❌ 未识别到任何题目")
    
    # 清理临时文件
    if os.path.exists(extract_dir):
        shutil.rmtree(extract_dir)
        print(f"\n已清理临时文件")

if __name__ == '__main__':
    main()
