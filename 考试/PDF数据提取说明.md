# 全国公共科目考试题库数据提取说明

## 问题说明

PDF文件 `附件2：出租汽车从业资格全国公共科目考试题库.pdf` 是**扫描版PDF**（图片格式），无法直接提取文本内容。

## 解决方案

### 方案1：使用OCR工具（推荐）

你可以使用以下工具将PDF转换为可编辑文本：

1. **Adobe Acrobat Pro**
   - 打开PDF文件
   - 选择"编辑PDF" → "识别文本"
   - 导出为Word或文本文件

2. **在线OCR工具**
   - 访问 https://www.onlineocr.net/ 或 https://www.pdf2go.com/
   - 上传PDF文件
   - 选择输出格式为TXT或Word
   - 下载转换后的文件

3. **手机APP**
   - 扫描全能王（CamScanner）
   - 白描
   - 使用OCR功能识别文字

### 方案2：手动录入

如果题目数量不多，可以手动将题目录入到Excel或Word中，格式如下：

```
序号 | 答案 | 题目内容
1    | 对   | 出租汽车驾驶员从业资格全国公共科目考试实行全国统一考试大纲。
2    | 错   | 申请参加出租汽车驾驶员从业资格考试的，应当取得相应准驾车型机动车驾驶证并具有2年以上驾驶经历。
```

### 方案3：使用Python脚本（技术方案）

如果你有Python环境，可以使用以下代码：

```python
import pdf2image
from PIL import Image
import pytesseract

# 将PDF转换为图片
images = pdf2image.convert_from_path('附件2：出租汽车从业资格全国公共科目考试题库.pdf')

# 使用OCR识别文字
for i, image in enumerate(images):
    text = pytesseract.image_to_string(image, lang='chi_sim')
    print(f"第{i+1}页内容：")
    print(text)
```

需要安装的库：
```bash
pip install pdf2image pytesseract pillow
```

## 数据格式要求

提取完成后，请将数据保存为以下格式之一：

### 格式1：Excel文件
- 列A：序号
- 列B：答案（对/错）
- 列C：题目内容

### 格式2：JSON文件
```json
[
  {
    "id": 1,
    "content": "题目内容",
    "answer": "对"
  }
]
```

## 下一步

提取数据后，我可以帮你：
1. 将数据转换为应用可用的格式
2. 更新 `national_data.js` 文件
3. 添加完整的全国公共科目题库到应用中

请选择合适的方案提取数据，然后将文件发给我，我会立即更新应用！