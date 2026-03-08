# 使用指南

## 基本用法

### 分析单个文件

```bash
python run.py --file <文件路径>
```

**示例：**

```bash
python run.py --file data/examples/simple.py
python run.py --file data/examples/complex.py
python run.py --file data/examples/very_complex.py
```

### 分析目录

```bash
python run.py --dir <目录路径>
```

**示例：**

```bash
python run.py --dir data/examples/
python run.py --dir ./my_project/
```

## 高级用法

### 生成多首诗歌

使用 `--count` 参数生成多首不同风格的诗歌：

```bash
python run.py --file data/examples/simple.py --count 5
```

输出将包含 5 首诗歌，每首都有不同的元素组合。

### 指定诗歌风格

使用 `--style` 参数选择诗歌风格：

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

### 选择语言

使用 `--lang` 参数选择输出语言：

```bash
# 英文
python run.py --file data/examples/simple.py --lang en

# 中文
python run.py --file data/examples/simple.py --lang zh
```

## 命令行参数

| 参数 | 说明 | 示例 |
|------|------|------|
| `--file` | 分析单个 Python 文件 | `--file simple.py` |
| `--dir` | 分析目录中的所有 Python 文件 | `--dir ./examples/` |
| `--count` | 生成诗歌的数量 | `--count 5` |
| `--style` | 诗歌风格（tech, romantic, abstract, haiku） | `--style romantic` |
| `--lang` | 语言（en, zh） | `--lang zh` |
| `--help` | 显示帮助信息 | `--help` |

## 输出说明

### 复杂度指标

分析结果会显示代码的复杂度指标：

```
复杂度指标:
  圈复杂度: 3
  代码行数: 29
  函数数量: 3
```

- **圈复杂度**: 代码的复杂程度，数值越高越复杂
- **代码行数**: 代码的总行数
- **函数数量**: 代码中的函数数量

### 诗歌输出

生成的诗歌包含以下信息：

```
[1] Code Simplicity
Code Simplicity
smooth road simple
The short short verse
With focused focused beam
5 simple
```

- **标题**: 根据复杂度生成的诗歌标题
- **诗歌内容**: 使用复杂度元素生成的诗歌

### 诗歌评分

系统会自动对诗歌进行评分：

```
诗歌评分: 83.75/100
```

评分基于四个维度：
- 意象丰富度 (25%)
- 韵律 (25%)
- 结构合理性 (25%)
- 语义连贯性 (25%)

### 分析耗时

显示分析所用的时间：

```
分析耗时: 0.00 秒
```

## 示例场景

### 场景 1: 分析个人项目

```bash
# 分析整个项目目录
python run.py --dir /path/to/my_project/
```

### 场景 2: 对比不同代码的复杂度

```bash
# 分析多个文件
python run.py --file code1.py --file code2.py --file code3.py
```

### 场景 3: 批量分析代码库

```bash
# 分析整个项目目录，生成 3 首诗歌
python run.py --dir /path/to/my_project/ --count 3
```

### 场景 4: 生成不同风格的诗歌

```bash
# 生成科技风格
python run.py --file complex.py --style tech

# 生成浪漫风格
python run.py --file complex.py --style romantic

# 生成抽象风格
python run.py --file complex.py --style abstract
```

## 配置文件

可以在 `config.json` 中设置默认参数：

```json
{
  "poem_style": "tech",
  "output_format": "text",
  "visualization": true,
  "language": "en",
  "color_output": true,
  "count": 1,
  "progress": true
}
```

命令行参数会覆盖配置文件中的设置。

## 故障排除

### 问题: 找不到文件

**错误信息**: `错误: 文件不存在: xxx.py`

**解决方法**:
1. 检查文件路径是否正确
2. 使用绝对路径或相对路径
3. 确保文件存在且可读

### 问题: 目录中没有找到 Python 文件

**错误信息**: `目录中没有找到 Python 文件`

**解决方法**:
1. 确保目录中包含 `.py` 文件
2. 检查目录路径是否正确
3. 使用 `-r` 参数递归搜索子目录

### 问题: 模块未找到错误

**错误信息**: `ModuleNotFoundError: No module named 'radon'`

**解决方法**:
```bash
pip install -r requirements.txt
```

## 下一步

- 查看 [API 文档](API.md) 了解详细的 API 说明
- 查看 [示例集合](EXAMPLES.md) 获取更多使用示例
- 查看 [安装指南](INSTALLATION.md) 了解安装方法