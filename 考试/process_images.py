#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量处理图片并提取题目
由于无法直接OCR，这里提供手动录入的模板
"""

import os
import json

def main():
    image_dir = 'temp_docx'
    
    # 获取所有图片
    images = sorted([f for f in os.listdir(image_dir) if f.endswith('.png')])
    
    print(f"找到 {len(images)} 张图片")
    print()
    print("请按顺序查看每张图片，手动录入题目")
    print("格式：序号 | 题目内容 | 答案（对/错）")
    print()
    
    questions = []
    
    for i, img in enumerate(images, 1):
        print(f"\n图片 {i}/{len(images)}: {img}")
        print("-" * 50)
        print("请查看图片并录入题目（输入空行结束本图片）")
        print()
        
        while True:
            line = input(f"题目 {len(questions)+1} (格式: 序号|内容|答案): ").strip()
            if not line:
                break
            
            parts = line.split('|')
            if len(parts) >= 3:
                try:
                    q_id = int(parts[0].strip())
                    content = parts[1].strip()
                    answer = parts[2].strip()
                    
                    answer_index = 0 if answer == '对' else 1
                    
                    questions.append({
                        'id': q_id,
                        'content': content,
                        'options': ['对', '错'],
                        'answer': answer_index,
                        'analysis': f'正确答案：{answer}'
                    })
                    
                    print(f"✓ 已添加第 {q_id} 题")
                except:
                    print("✗ 格式错误，请重试")
            else:
                print("✗ 格式错误，请使用：序号|内容|答案")
    
    # 保存结果
    if questions:
        # 保存为JS文件
        js_content = "// 全国公共科目考试题库 - 手动录入\n"
        js_content += "const nationalQuestionsData = [\n"
        
        for i, q in enumerate(questions):
            js_content += f"  {{\n"
            js_content += f"    id: {q['id']},\n"
            js_content += f"    content: \"{q['content']}\",\n"
            js_content += f"    options: [\"对\", \"错\"],\n"
            js_content += f"    answer: {q['answer']},\n"
            js_content += f"    analysis: \"{q['analysis']}\"\n"
            js_content += f"  }}{',' if i < len(questions) - 1 else ''}\n"
        
        js_content += "];\n"
        
        with open('national_data_manual.js', 'w', encoding='utf-8') as f:
            f.write(js_content)
        
        print(f"\n✅ 完成！共录入 {len(questions)} 道题目")
        print(f"已保存到 national_data_manual.js")
    else:
        print("\n未录入任何题目")

if __name__ == '__main__':
    main()
