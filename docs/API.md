# API 文档

## 模块概述

Code Complexity to Poetry 提供以下核心模块：

1. `complexity_analyzer.py` - 代码复杂度分析
2. `complexity_mapper.py` - 复杂度指标映射
3. `complexity_to_poetry.py` - 复杂度到诗歌元素转换
4. `poem_generator.py` - 诗歌生成引擎
5. `poem_scorer.py` - 诗歌评分
6. `visualizer.py` - 结果可视化
7. `cli.py` - 命令行接口

## 核心函数

### complexity_analyzer 模块

#### `analyze_complexity(filepath)`

分析单个文件的复杂度指标。

**参数：**
- `filepath` (str): Python 文件路径

**返回：**
- `dict`: 包含复杂度指标的字典：
  ```python
  {
      'cyclomatic_complexity': int,  # 圈复杂度
      'lines_of_code': int,           # 代码行数
      'function_count': int           # 函数数量
  }
  ```

**异常：**
- `FileNotFoundError`: 文件不存在
- `ValueError`: 不是 Python 文件或分析失败

**示例：**
```python
from complexity_analyzer import analyze_complexity

metrics = analyze_complexity('simple.py')
print(f"圈复杂度: {metrics['cyclomatic_complexity']}")
```

#### `analyze_directory(directory)`

递归分析目录下所有 Python 文件。

**参数：**
- `directory` (str): 要分析的目录路径

**返回：**
- `list`: 包含所有文件分析结果的列表：
  ```python
  [
      {
          'filepath': str,
          'filename': str,
          'metrics': {
              'cyclomatic_complexity': int,
              'lines_of_code': int,
              'function_count': int
          }
      },
      ...
  ]
  ```

**示例：**
```python
from complexity_analyzer import analyze_directory

results = analyze_directory('./examples/')
for result in results:
    print(f"{result['filename']}: {result['metrics']['cyclomatic_complexity']}")
```

### complexity_mapper 模块

#### `get_cyclomatic_complexity_level(complexity)`

获取圈复杂度等级。

**参数：**
- `complexity` (int): 圈复杂度数值

**返回：**
- `str`: 复杂度等级（simple, complex, very_complex, extremely_complex）

**示例：**
```python
from complexity_mapper import get_cyclomatic_complexity_level

level = get_cyclomatic_complexity_level(7)
print(level)  # 输出: complex
```

### complexity_to_poetry 模块

#### `map_to_elements(metrics)`

将复杂度指标转换为诗歌元素。

**参数：**
- `metrics` (dict): 复杂度指标字典

**返回：**
- `dict`: 包含诗歌元素的字典：
  ```python
  {
      'cyclomatic': {
          'level': str,
          'adjectives': [str],
          'metaphors': [str],
          'numbers': [str]
      },
      'lines': {...},
      'functions': {...}
  }
  ```

**示例：**
```python
from complexity_to_poetry import map_to_elements

metrics = {
    'cyclomatic_complexity': 7,
    'lines_of_code': 150,
    'function_count': 5
}
elements = map_to_elements(metrics)
print(elements['cyclomatic']['metaphors'])
```

#### `generate_poem_structure(elements)`

根据元素生成诗歌结构。

**参数：**
- `elements` (dict): 诗歌元素字典

**返回：**
- `dict`: 诗歌结构配置：
  ```python
  {
      'lines': int,      # 行数
      'stanzas': int,    # 分节数
      'line_length': int # 每行长度
  }
  ```

### poem_generator 模块

#### `generate_poem(elements, structure, style="tech")`

生成诗歌。

**参数：**
- `elements` (dict): 诗歌元素字典
- `structure` (dict): 诗歌结构字典
- `style` (str): 诗歌风格（tech, romantic, abstract, haiku）

**返回：**
- `str`: 生成的诗歌

**示例：**
```python
from poem_generator import generate_poem

elements = {
    'cyclomatic': {'level': 'simple', 'metaphors': ['path'], 'adjectives': ['simple']}
}
structure = {'lines': 4, 'stanzas': 1, 'line_length': 15}

poem = generate_poem(elements, structure, style='tech')
print(poem)
```

#### `generate_multiple_poems(metrics_list, count=1, style="tech")`

生成多首诗歌。

**参数：**
- `metrics_list` (list): 复杂度指标列表
- `count` (int): 要生成的诗歌数量
- `style` (str): 诗歌风格

**返回：**
- `list`: 生成的诗歌列表

**示例：**
```python
from poem_generator import generate_multiple_poems

metrics_list = [
    {'cyclomatic_complexity': 3, 'lines_of_code': 29, 'function_count': 3},
    {'cyclomatic_complexity': 8, 'lines_of_code': 85, 'function_count': 4}
]

poems = generate_multiple_poems(metrics_list, count=3, style='tech')
for poem in poems:
    print(poem)
```

### poem_scorer 模块

#### `score_poem(poem, elements)`

评分诗歌。

**参数：**
- `poem` (str): 诗歌内容
- `elements` (dict): 诗歌元素字典

**返回：**
- `float`: 诗歌评分（0-100）

**示例：**
```python
from poem_scorer import score_poem

poem = """
Simple path
The short verse
With few threads
Simple elements
"""

elements = {
    'cyclomatic': {
        'level': 'simple',
        'metaphors': ['path', 'road'],
        'adjectives': ['simple', 'clean']
    }
}

score = score_poem(poem, elements)
print(f"诗歌评分: {score}/100")
```

#### `get_poem_recommendation(metrics)`

根据复杂度推荐诗歌风格。

**参数：**
- `metrics` (dict): 复杂度指标字典

**返回：**
- `str`: 推荐的诗歌风格（simple, tech, romantic, abstract）

**示例：**
```python
from poem_scorer import get_poem_recommendation

metrics = {
    'cyclomatic_complexity': 7,
    'lines_of_code': 150,
    'function_count': 5
}

style = get_poem_recommendation(metrics)
print(style)  # 输出: tech
```

### visualizer 模块

#### `plot_complexity(metrics_list, output_file="complexity_plot.png")`

生成复杂度分布图。

**参数：**
- `metrics_list` (list): 复杂度指标列表
- `output_file` (str): 输出文件路径

**示例：**
```python
from visualizer import plot_complexity

metrics_list = [
    {'filename': 'simple.py', 'metrics': {'cyclomatic_complexity': 3, 'lines_of_code': 29, 'function_count': 3}},
    {'filename': 'complex.py', 'metrics': {'cyclomatic_complexity': 8, 'lines_of_code': 85, 'function_count': 4}}
]

plot_complexity(metrics_list, 'complexity.png')
```

#### `plot_poem_comparison(poems, metrics_list, output_file="poem_comparison.png")`

比较不同诗歌的复杂度。

**参数：**
- `poems` (list): 诗歌列表
- `metrics_list` (list): 复杂度指标列表
- `output_file` (str): 输出文件路径

**示例：**
```python
from visualizer import plot_poem_comparison

poems = ["Line 1\nLine 2\nLine 3", "Line 1\nLine 2\nLine 3\nLine 4\nLine 5"]
metrics_list = [
    {'cyclomatic_complexity': 3, 'lines_of_code': 29, 'function_count': 3},
    {'cyclomatic_complexity': 8, 'lines_of_code': 85, 'function_count': 4}
]

plot_poem_comparison(poems, metrics_list, 'comparison.png')
```

## 类 API

### PoemGenerator 类

诗歌生成器类。

**初始化：**
```python
generator = PoemGenerator(style="tech", language="en")
```

**方法：**
- `generate_poem(elements, structure)`: 生成诗歌
- `generate_multiple_poems(metrics_list, count)`: 生成多首诗歌
- `_generate_title(elements)`: 生成诗歌标题

**示例：**
```python
from poem_generator import PoemGenerator

generator = PoemGenerator(style="romantic")
poem = generator.generate_poem(elements, structure)
```

### PoemScorer 类

诗歌评分器类。

**初始化：**
```python
scorer = PoemScorer()
```

**方法：**
- `score_poem(poem, elements)`: 评分诗歌
- `get_poem_recommendation(metrics)`: 获取诗歌风格推荐

**示例：**
```python
from poem_scorer import PoemScorer

scorer = PoemScorer()
score = scorer.score_poem(poem, elements)
```

## 完整示例

```python
from complexity_analyzer import analyze_complexity
from complexity_to_poetry import map_to_elements, generate_poem_structure
from poem_generator import PoemGenerator
from poem_scorer import score_poem

# 1. 分析代码复杂度
metrics = analyze_complexity('complex.py')
print(f"复杂度指标: {metrics}")

# 2. 转换为诗歌元素
elements = map_to_elements(metrics)
print(f"诗歌元素: {elements}")

# 3. 生成诗歌结构
structure = generate_poem_structure(elements)

# 4. 生成诗歌
generator = PoemGenerator(style='tech')
poem = generator.generate_poem(elements, structure)
print(f"\n生成的诗歌:\n{poem}")

# 5. 评分
score = score_poem(poem, elements)
print(f"诗歌评分: {score}/100")
```

## 错误处理

所有核心函数都包含错误处理：

```python
try:
    metrics = analyze_complexity('nonexistent.py')
except FileNotFoundError as e:
    print(f"文件不存在: {e}")
except ValueError as e:
    print(f"分析失败: {e}")
```