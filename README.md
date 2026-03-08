# Code Complexity to Poetry 🎭

将 Python 代码的复杂度指标转化为诗歌，探索技术数据的美学表达。

> **一个将代码复杂度转化为艺术诗歌的创新项目**

## 功能特性 ✨

- 🔍 **代码复杂度分析**：使用 radon 库分析 Python 代码的圈复杂度、代码行数、函数数量、类数量
- 🎨 **多风格诗歌生成**：支持浪漫、科技、抽象、俳句四种诗歌风格
- 🌐 **多语言支持**：支持中英文双语诗歌生成
- 📊 **可视化图表**：生成复杂度分布图表和诗歌对比
- 📝 **代码片段关联**：将代码片段嵌入诗歌中，提供代码引用
- 🚀 **批量处理**：支持批量分析多个项目，生成综合诗歌和报告
- 💻 **Web 界面**：提供基于 Flask 的 Web 界面，支持浏览器访问
- ⚙️ **配置文件**：支持自定义配置文件，个性化诗歌生成
- 📈 **诗歌评分**：根据复杂度自动推荐诗歌风格
- 🧪 **完整测试**：91 个单元测试，覆盖率完善

## 安装

```bash
# 克隆项目
cd code-poetry

# 安装依赖
pip install -r requirements.txt
```

**依赖列表：**
- `radon>=5.0.0` - 代码复杂度分析
- `matplotlib>=3.7.0` - 可视化图表
- `flask>=2.0.0` - Web 应用

## 使用方法

### 方式一：命令行界面（CLI）

#### 分析单个文件

```bash
python -m src.cli --file data/examples/simple.py
```

#### 分析目录

```bash
python -m src.cli --dir data/examples/
```

#### 生成多首诗歌

```bash
python -m src.cli --dir data/examples/ --count 5
```

#### 指定诗歌风格

```bash
python -m src.cli --dir data/examples/ --style romantic
```

#### 选择语言

```bash
python -m src.cli --dir data/examples/ --lang zh
```

#### 使用配置文件

```bash
python -m src.cli --dir data/examples/ --config config.json
```

### 方式二：Python API

#### 分析单个文件

```python
from complexity_analyzer import analyze_complexity
from code_poem_generator import generate_code_poem

# 分析代码
metrics = analyze_complexity('data/examples/simple.py')

# 生成诗歌
poems = generate_code_poem('data/examples/simple.py', style='tech', language='en', count=1)
```

#### 批量分析

```python
from batch_processor import analyze_multiple_projects, generate_batch_report

projects = [
    {'filepath': 'project1.py', 'metadata': {'name': 'Project 1'}},
    {'filepath': 'project2.py', 'metadata': {'name': 'Project 2'}}
]

metrics_list, summary_stats = analyze_multiple_projects(projects)
report = generate_batch_report(projects, 'batch_report.txt', count=2)
```

### 方式三：Web 界面

```bash
# 启动 Web 应用
python -m src.web_app

# 访问浏览器
http://127.0.0.1:5000
```

**Web 界面功能：**
- 📤 文件上传：支持拖拽或点击上传 Python 文件
- 🎨 风格选择：四种诗歌风格（科技、浪漫、抽象、俳句）
- 🌍 语言选择：支持中英文
- 📊 实时分析：显示复杂度指标卡片
- 📝 诗歌展示：显示生成的诗歌内容
- 📥 下载功能：支持下载诗歌为文本文件

### 方式四：Python 脚本

```python
import sys
sys.path.insert(0, 'src')

from complexity_analyzer import analyze_complexity
from code_poem_generator import CodePoemGenerator
from complexity_to_poetry import map_to_elements, generate_poem_structure
from visualizer import plot_complexity
from poem_scorer import get_poem_recommendation

# 分析代码
metrics = analyze_complexity('data/examples/simple.py')

# 获取诗歌推荐
recommendation = get_poem_recommendation(metrics)
print(f"推荐风格: {recommendation}")

# 生成诗歌
generator = CodePoemGenerator(style='tech', language='en')
elements = map_to_elements(metrics)
structure = generate_poem_structure(elements)
poem = generator.generate_code_poem('data/examples/simple.py', elements, structure)

# 生成可视化
plot_complexity([metrics], 'complexity_report.png')
```

## 项目结构

```
code-poetry/
├── src/                      # 源代码目录
│   ├── complexity_mapper.py  # 复杂度映射规则
│   ├── complexity_analyzer.py # 代码复杂度分析工具
│   ├── complexity_to_poetry.py # 复杂度到诗歌元素转换
│   ├── poem_generator.py     # 诗歌生成引擎
│   ├── poem_scorer.py        # 诗歌评分模块
│   ├── visualizer.py         # 结果可视化模块
│   ├── cli.py                # 命令行接口
│   ├── config_loader.py      # 配置加载模块
│   ├── code_fragment_extractor.py # 代码片段提取模块
│   ├── code_poem_generator.py    # 代码诗歌生成器
│   ├── batch_processor.py    # 批量处理模块
│   └── web_app.py            # Web 应用模块
├── templates/                # 诗歌模板
│   ├── poem_template.txt     # 英文基础模板
│   ├── zh.poem.txt           # 中文模板
│   ├── tech.poem.txt         # 科技风格模板
│   ├── romantic.poem.txt     # 浪漫风格模板
│   ├── abstract.poem.txt     # 抽象风格模板
│   └── haiku.poem.txt        # 俳句风格模板
├── data/                     # 数据目录
│   └── examples/             # 示例代码
│       ├── simple.py         # 简单代码示例
│       ├── complex.py        # 复杂代码示例
│       ├── very_complex.py   # 非常复杂代码示例
│       └── README.md         # 示例说明
├── tests/                    # 测试目录
│   ├── test_complexity_analyzer.py
│   ├── test_complexity_to_poetry.py
│   ├── test_poem_generator.py
│   ├── test_visualizer.py
│   ├── test_poem_scorer.py
│   ├── test_config_loader.py
│   ├── test_multilingual.py
│   ├── test_styles.py
│   ├── test_code_fragment.py
│   ├── test_batch_processor.py
│   └── test_web_app.py
├── docs/                     # 文档目录
├── requirements.txt          # 依赖列表
├── config.json               # 配置文件
├── config.example.json       # 配置示例
├── run.py                    # 入口脚本
└── README.md
```

## 配置

### 配置文件 (config.json)

```json
{
  "poem_style": "tech",
  "output_format": "text",
  "visualization": true,
  "language": "en",
  "color_output": true,
  "progress": true,
  "count": 1
}
```

**配置项说明：**
- `poem_style`: 诗歌风格（tech, romantic, abstract, haiku）
- `output_format`: 输出格式（text, html）
- `visualization`: 是否生成可视化图表（true, false）
- `language`: 语言（en, zh）
- `color_output`: 是否使用颜色输出（true, false）
- `progress`: 是否显示进度（true, false）
- `count`: 生成诗歌数量

### 配置示例 (config.example.json)

```json
{
  "poem_style": "romantic",
  "output_format": "text",
  "visualization": true,
  "language": "zh",
  "color_output": true,
  "progress": true,
  "count": 3
}
```

## 测试

```bash
# 运行所有测试
python -m pytest tests/ -v

# 运行特定测试文件
python -m pytest tests/test_complexity_analyzer.py -v

# 查看测试覆盖率
python -m pytest tests/ --cov=src --cov-report=html
```

**测试统计：**
- 总测试数：92
- 通过：91
- 跳过：1
- 覆盖率：完善

## 示例

### 示例 1：分析简单代码

```bash
$ python -m src.cli --file data/examples/simple.py --style tech --count 2

🔍 分析文件: data/examples/simple.py

📊 复杂度指标:
  圈复杂度: 3
  代码行数: 29
  函数数量: 3
  类数量: 0

🎨 生成诗歌 (风格: tech, 语言: en):
[诗歌 1]
Simple paths wind through the code,
Clear streams of logic flow,
Compact lines in elegant design,
Simple threads in digital domain.

[代码引用: add]
行 7: def add(a, b): return a + b

[诗歌 2]
Simple paths wind through the code,
Clear streams of logic flow,
Compact lines in elegant design,
Simple threads in digital domain.

[代码引用: multiply]
行 12: def multiply(a, b): return a * b
```

### 示例 2：批量分析多个项目

```bash
$ python -m src.batch_processor --projects project1,project2 --output report.txt

开始批量分析 2 个项目...

✓ 项目 1/2: project1.py
  圈复杂度: 13
  代码行数: 99
  函数数量: 4

✓ 项目 2/2: project2.py
  圈复杂度: 52
  代码行数: 249
  函数数量: 6

✓ 批量分析报告已生成: report.txt

批量处理完成!
输出文件: report.txt
生成诗歌: 2 首
```

### 示例 3：Web 界面使用

1. 启动 Web 应用：
   ```bash
   python -m src.web_app
   ```

2. 访问浏览器：
   ```
   http://127.0.0.1:5000
   ```

3. 上传 Python 文件，选择风格和语言

4. 查看生成的诗歌和复杂度指标

5. 下载诗歌为文本文件

## 诗歌风格说明

### 🚀 科技风格 (Tech)
- 特点：现代、简洁、技术感
- 元素：使用科技相关隐喻（路径、流、线程、域）
- 适用：技术文档、代码分析

### 💕 浪漫风格 (Romantic)
- 特点：柔和、情感化、诗意
- 元素：使用浪漫隐喻（微风、细流、轻语、梦境）
- 适用：情感化表达、创意项目

### 🌌 抽象风格 (Abstract)
- 特点：抽象、概念化、艺术感
- 元素：使用抽象隐喻（道路、路径、空间、维度）
- 适用：概念性项目、艺术表达

### 🎋 俳句风格 (Haiku)
- 特点：简洁、凝练、传统
- 结构：5-7-5 行格式
- 适用：简洁表达、禅意风格

## 代码片段关联

项目支持将代码片段嵌入诗歌中，提供代码引用：

```python
from code_poem_generator import generate_code_poem

poems = generate_code_poem(
    'data/examples/simple.py',
    style='tech',
    language='en',
    count=1
)

# 诗歌中会包含代码引用：
# [代码引用: 函数名]
# 行号: 代码片段
```

**代码引用优先级：**
1. 复杂函数（圈复杂度 >= 5）
2. 所有函数
3. 类定义
4. 长行代码
5. 导入语句

## 批量处理功能

批量处理支持：
- 多文件同时分析
- 生成综合统计信息
- 生成综合诗歌
- 生成详细报告

```python
from batch_processor import generate_batch_report

report = generate_batch_report(
    project_list,
    output_file='batch_report.txt',
    count=2
)
```

## 可视化功能

支持生成多种可视化图表：

```python
from visualizer import plot_complexity, plot_poem_comparison

# 复杂度分布图
plot_complexity(metrics_list, 'complexity_report.png')

# 诗歌对比图
plot_poem_comparison(poems, metrics_list, 'poem_comparison.png')

# 复杂度分布直方图
plot_complexity_distribution(metrics_list, 'complexity_distribution.png')
```

## 诗歌评分功能

根据代码复杂度自动推荐诗歌风格：

```python
from poem_scorer import get_poem_recommendation

metrics = {
    'cyclomatic_complexity': 7,
    'lines_of_code': 150,
    'function_count': 5
}

recommendation = get_poem_recommendation(metrics)
# 返回: 'romantic' 或 'abstract'
```

## 依赖安装

```bash
# 安装所有依赖
pip install -r requirements.txt

# 仅安装核心依赖
pip install radon matplotlib flask
```

## 开发

```bash
# 安装开发依赖
pip install pytest pytest-cov

# 运行测试
python -m pytest tests/ -v

# 运行测试并生成覆盖率报告
python -m pytest tests/ --cov=src --cov-report=html
```

## 许可证

MIT License - 详见 LICENSE 文件

## 贡献

欢迎提交 Issue 和 Pull Request！

## 致谢

- [radon](https://radon.readthedocs.io/) - Python 代码复杂度分析工具
- [matplotlib](https://matplotlib.org/) - Python 绘图库
- [flask](https://flask.palletsprojects.com/) - Web 框架

## 联系方式

如有问题或建议，请提交 Issue。

---

**Code Complexity to Poetry** - 探索代码与诗歌的跨界之美 🎭

---

## 支持作者

如果您觉得这个项目对您有帮助，欢迎打赏支持！

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| 币种 | 地址 |
|------|------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
