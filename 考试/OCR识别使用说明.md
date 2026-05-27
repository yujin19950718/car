# 全国公共科目考试题库OCR识别工具使用说明

## 📋 工具简介

这个Python脚本可以自动从Word文档中提取图片，并使用OCR技术识别图片中的文字，最终生成应用可用的题库数据文件。

## 🔧 环境准备

### 1. 安装Python
- 访问 https://www.python.org/downloads/
- 下载并安装Python 3.7或更高版本
- **重要**：安装时勾选"Add Python to PATH"

### 2. 安装Tesseract OCR

#### Windows用户：
1. 访问 https://github.com/UB-Mannheim/tesseract/wiki
2. 下载最新版本的安装程序（如 tesseract-ocr-w64-setup-5.3.3.20231005.exe）
3. 运行安装程序，记住安装路径（如 `C:\Program Files\Tesseract-OCR`）
4. **添加到环境变量**：
   - 右键"此电脑" → 属性 → 高级系统设置
   - 环境变量 → 系统变量 → Path → 编辑
   - 新建 → 输入Tesseract安装路径（如 `C:\Program Files\Tesseract-OCR`）
   - 确定保存

#### 安装中文语言包：
1. 打开Tesseract安装目录
2. 找到 `tessdata` 文件夹
3. 下载中文语言包：
   - 访问 https://github.com/tesseract-ocr/tessdata
   - 下载 `chi_sim.traineddata` 文件
   - 放到 `tessdata` 文件夹中

### 3. 安装Python依赖

双击运行 `安装依赖.bat` 文件，或手动运行：
```bash
pip install pillow pytesseract
```

## 🚀 使用方法

### 步骤1：准备文件
确保以下文件在同一目录：
- `ocr_extract.py`（识别脚本）
- `附件2：出租汽车从业资格全国公共科目考试题库.docx`（Word文档）

### 步骤2：运行脚本

打开命令提示符（CMD），进入文件所在目录：
```bash
cd c:\Users\93937\Desktop\考试
python ocr_extract.py
```

或直接双击运行（如果Python已正确配置）。

### 步骤3：等待识别完成

脚本会自动：
1. 解压Word文档
2. 提取所有图片
3. 逐页进行OCR识别
4. 解析题目和答案
5. 生成数据文件

识别过程可能需要几分钟，请耐心等待。

### 步骤4：使用识别结果

识别完成后，会生成两个文件：
- `national_questions_ocr.json` - JSON格式题库
- `national_data_new.js` - 可直接使用的JavaScript文件

**替换应用数据**：
1. 将 `national_data_new.js` 重命名为 `national_data.js`
2. 替换应用目录中的原 `national_data.js`
3. 刷新应用即可看到新题目

## 📁 文件说明

| 文件 | 说明 |
|------|------|
| `ocr_extract.py` | OCR识别主程序 |
| `安装依赖.bat` | 一键安装Python依赖 |
| `national_data_new.js` | 生成的题库数据文件 |
| `national_questions_ocr.json` | JSON格式题库（备用） |
| `temp_docx_extract/` | 临时解压目录（自动清理） |

## ⚠️ 注意事项

### 识别准确率
- OCR识别准确率约为85-95%
- 可能会有少量识别错误
- 建议识别后人工检查一遍

### 常见问题

**问题1：提示"Tesseract OCR未安装"**
- 解决方案：安装Tesseract并添加到PATH环境变量

**问题2：中文识别乱码**
- 解决方案：下载并安装chi_sim中文语言包

**问题3：识别速度慢**
- 正常现象，图片越多识别时间越长
- 可以边识别边做其他事情

**问题4：识别结果为空**
- 检查Word文档是否为图片格式
- 检查图片清晰度
- 尝试调整OCR参数

## 🔍 手动检查识别结果

识别完成后，建议打开 `national_data_new.js` 检查：

1. 题目数量是否正确
2. 题目内容是否完整
3. 答案是否正确（对/错）
4. 是否有乱码或错误字符

如有错误，可以：
- 手动编辑 `national_data_new.js` 修正
- 或重新运行识别脚本

## 📞 技术支持

如果遇到问题：
1. 检查Tesseract是否正确安装：`tesseract --version`
2. 检查中文语言包是否存在：`dir "C:\Program Files\Tesseract-OCR\tessdata\chi_sim.traineddata"`
3. 查看错误提示，根据提示解决问题

## ✅ 验证安装

在命令提示符中运行以下命令验证安装：

```bash
# 检查Python
python --version

# 检查Tesseract
tesseract --version

# 检查中文语言包
tesseract --list-langs | findstr chi_sim
```

如果以上命令都能正常执行，说明环境配置正确！

## 🎯 下一步

1. 配置好环境
2. 运行识别脚本
3. 检查识别结果
4. 替换应用数据
5. 开始练习！

祝你考试顺利！🎉
