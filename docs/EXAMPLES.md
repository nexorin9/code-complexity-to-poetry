# 示例集合

## 基础示例

### 示例 1: 分析简单代码

**代码文件**: `data/examples/simple.py`

```bash
python run.py --file data/examples/simple.py
```

**输出：**
```
============================================================
分析文件: data/examples/simple.py
============================================================

复杂度指标:
  圈复杂度: 3
  代码行数: 29
  函数数量: 3

生成的 1 首诗歌 (tech 风格):
------------------------------------------------------------

[1] Code Simplicity
Code Simplicity
smooth road simple
The short short verse
With focused focused beam
5 simple

诗歌评分: 83.75/100
分析耗时: 0.00 秒
```

### 示例 2: 分析复杂代码

**代码文件**: `data/examples/complex.py`

```bash
python run.py --file data/examples/complex.py --style romantic
```

**输出预览：**
```
复杂度指标:
  圈复杂度: 8
  代码行数: 85
  函数数量: 4

生成的 1 首诗歌 (romantic 风格):
------------------------------------------------------------

[1] Code Complexity
Complex Complexity
labyrinth intricate
The medium-length narrative
With several ensemble
8 complex
```

### 示例 3: 分析非常复杂代码

**代码文件**: `data/examples/very_complex.py`

```bash
python run.py --file data/examples/very_complex.py --style abstract
```

**输出预览：**
```
复杂度指标:
  圈复杂度: 15
  代码行数: 210
  函数数量: 6

生成的 1 首诗歌 (abstract 风格):
------------------------------------------------------------

[1] Code Complexity
maze deeply nested
The long epic tale
With many river of functions
20 complex
```

## 高级示例

### 示例 4: 生成多首诗歌

```bash
python run.py --dir data/examples/ --count 5 --style tech
```

**说明：**
- 分析 `data/examples/` 目录下的所有代码
- 为每个文件生成 5 首不同风格的诗歌
- 使用科技风格

### 示例 5: 对比不同风格

```bash
# 科技风格
python run.py --file data/examples/simple.py --style tech

# 浪漫风格
python run.py --file data/examples/simple.py --style romantic

# 抽象风格
python run.py --file data/examples/simple.py --style abstract

# 俳句风格
python run.py --file data/examples/simple.py --style haiku
```

**说明：**
- 同一代码生成不同风格的诗歌
- 展示诗歌风格对表达的影响

### 示例 6: 批量分析项目

```bash
python run.py --dir /path/to/my_project/ --count 3
```

**说明：**
- 分析整个项目目录
- 为每个文件生成 3 首诗歌
- 使用默认配置

### 示例 7: 生成可视化图表

```python
from complexity_analyzer import analyze_directory
from visualizer import plot_complexity

# 分析目录
results = analyze_directory('data/examples/')

# 生成图表
plot_complexity(results, 'complexity_analysis.png')
```

**说明：**
- 使用 Python 脚本生成图表
- 保存为 `complexity_analysis.png`
- 包含复杂度分布、代码行数分布、函数数量分布

### 示例 8: 诗歌评分示例

```python
from poem_scorer import score_poem, get_poem_recommendation

# 简单诗歌
simple_poem = """
Simple path
The short verse
With few threads
Simple elements
"""

# 复杂诗歌
complex_poem = """
Complex path
The complex verse
With many threads
Complex elements
Deep nested depths
Weaving patterns
Nested depths
"""

# 简单代码指标
simple_metrics = {
    'cyclomatic_complexity': 3,
    'lines_of_code': 29,
    'function_count': 3
}

# 复杂代码指标
complex_metrics = {
    'cyclomatic_complexity': 15,
    'lines_of_code': 210,
    'function_count': 6
}

# 评分
simple_score = score_poem(simple_poem, {
    'cyclomatic': {
        'level': 'simple',
        'metaphors': ['path', 'road'],
        'adjectives': ['simple', 'clean']
    }
})

complex_score = score_poem(complex_poem, {
    'cyclomatic': {
        'level': 'very_complex',
        'metaphors': ['maze', 'forest'],
        'adjectives': ['complex', 'intricate']
    }
})

print(f"简单诗歌评分: {simple_score}/100")
print(f"复杂诗歌评分: {complex_score}/100")

# 推荐风格
print(f"\n简单代码推荐风格: {get_poem_recommendation(simple_metrics)}")
print(f"复杂代码推荐风格: {get_poem_recommendation(complex_metrics)}")
```

**输出：**
```
简单诗歌评分: 83.75/100
复杂诗歌评分: 72.50/100

简单代码推荐风格: simple
复杂代码推荐风格: romantic
```

## 工作流示例

### 工作流 1: 代码审查流程

```bash
# 1. 分析代码复杂度
python run.py --file new_feature.py

# 2. 如果复杂度过高，生成浪漫风格诗歌反思
python run.py --file new_feature.py --style romantic

# 3. 生成可视化图表
python run.py --file new_feature.py && python -c "from visualizer import plot_complexity; plot_complexity([{'filename': 'new_feature.py', 'metrics': analyze_complexity('new_feature.py')}], 'new_feature_complexity.png')"
```

### 工作流 2: 项目分析流程

```bash
# 1. 分析整个项目
python run.py --dir ./my_project/ --count 2

# 2. 生成复杂度报告
python -c "
from complexity_analyzer import analyze_directory
from visualizer import plot_complexity

results = analyze_directory('./my_project/')
plot_complexity(results, 'project_complexity.png')
print('复杂度报告已生成: project_complexity.png')
"
```

### 工作流 3: 诗歌创作流程

```python
# 诗歌创作脚本
from complexity_analyzer import analyze_complexity
from complexity_to_poetry import map_to_elements, generate_poem_structure
from poem_generator import PoemGenerator
from poem_scorer import score_poem

def create_poetry_from_code(filepath, style='tech'):
    """从代码生成诗歌"""
    # 分析代码
    metrics = analyze_complexity(filepath)
    elements = map_to_elements(metrics)
    structure = generate_poem_structure(elements)

    # 生成诗歌
    generator = PoemGenerator(style=style)
    poem = generator.generate_poem(elements, structure)

    # 评分
    score = score_poem(poem, elements)

    return poem, score, metrics

# 使用示例
poem, score, metrics = create_poetry_from_code('data/examples/complex.py', style='romantic')
print(f"诗歌评分: {score}/100")
print(f"复杂度: {metrics['cyclomatic_complexity']}")
print(f"\n诗歌:\n{poem}")
```

## 实际应用场景

### 场景 1: 教学示例

展示代码复杂度和诗歌的对应关系：

```bash
# 为学生展示简单代码的诗歌
python run.py --file data/examples/simple.py --style tech

# 为学生展示复杂代码的诗歌
python run.py --file data/examples/very_complex.py --style tech

# 对比分析
echo "=== 简单代码 ==="
python run.py --file data/examples/simple.py --count 1

echo "=== 复杂代码 ==="
python run.py --file data/examples/very_complex.py --count 1
```

### 场景 2: 代码美学探索

探索代码复杂度的美学表达：

```bash
# 生成不同风格的诗歌
python run.py --file data/examples/complex.py --style tech
python run.py --file data/examples/complex.py --style romantic
python run.py --file data/examples/complex.py --style abstract

# 对比诗歌风格对表达的影响
```

### 场景 3: 代码质量评估

使用诗歌评分系统评估代码质量：

```python
from complexity_analyzer import analyze_directory
from poem_scorer import score_poem, get_poem_recommendation

def assess_code_quality(filepath):
    """评估代码质量"""
    metrics = analyze_complexity(filepath)

    # 生成诗歌
    from complexity_to_poetry import map_to_elements, generate_poem_structure
    from poem_generator import PoemGenerator

    elements = map_to_elements(metrics)
    structure = generate_poem_structure(elements)
    generator = PoemGenerator(style='tech')
    poem = generator.generate_poem(elements, structure)

    # 评分
    score = score_poem(poem, elements)

    # 推荐风格
    style = get_poem_recommendation(metrics)

    return {
        'cyclomatic_complexity': metrics['cyclomatic_complexity'],
        'score': score,
        'recommendation': style,
        'poem': poem
    }

# 评估多个文件
for filename in ['simple.py', 'complex.py', 'very_complex.py']:
    result = assess_code_quality(f'data/examples/{filename}')
    print(f"\n{filename}:")
    print(f"  评分: {result['score']}/100")
    print(f"  推荐风格: {result['recommendation']}")
```

## 输出格式示例

### 文本格式

```text
============================================================
分析文件: data/examples/simple.py
============================================================

复杂度指标:
  圈复杂度: 3
  代码行数: 29
  函数数量: 3

生成的 1 首诗歌 (tech 风格):
------------------------------------------------------------

[1] Code Simplicity
Code Simplicity
smooth road simple
The short short verse
With focused focused beam
5 simple

诗歌评分: 83.75/100
分析耗时: 0.00 秒
```

### HTML 格式（扩展功能）

```bash
# 生成 HTML 报告
python run.py --file data/examples/simple.py --output-format html
```

## 故障排除示例

### 问题：分析目录时输出过多

**解决方法：**
```bash
# 使用 head 命令限制输出
python run.py --dir data/examples/ --count 1 | head -50
```

### 问题：需要保存输出到文件

**解决方法：**
```bash
# 重定向到文件
python run.py --file data/examples/simple.py > output.txt

# 同时保存诗歌和评分
python run.py --file data/examples/simple.py 2>&1 | tee output.txt
```

## 更多示例

查看项目根目录的 `data/examples/` 文件夹获取更多示例代码。

```bash
# 查看示例代码
ls data/examples/

# 查看示例说明
cat data/examples/README.md
```

## 贡献示例

欢迎贡献更多示例！请遵循以下格式：

```python
# 示例：[描述]
# 代码文件: data/examples/your_example.py
# 使用方法: python run.py --file data/examples/your_example.py
# 输出示例: [输出内容]
```

## 相关资源

- [安装指南](INSTALLATION.md)
- [使用指南](USAGE.md)
- [API 文档](API.md)
- [项目 README](../README.md)