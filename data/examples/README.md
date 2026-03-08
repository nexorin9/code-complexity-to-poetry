# 示例代码说明

本目录包含三个不同复杂度的 Python 示例代码，用于测试 Code Complexity to Poetry 工具。

## simple.py - 简单代码

**复杂度等级**: 简单 (1-5)

**特点**:
- 只有简单的加法、乘法和问候函数
- 没有复杂的条件判断
- 代码行数少（约 30 行）
- 函数数量少（3 个函数）

**适合测试**: 简单代码的复杂度分析和诗歌生成

---

## complex.py - 复杂代码

**复杂度等级**: 复杂 (6-10)

**特点**:
- 包含条件判断和算术运算
- 有循环和条件判断
- 代码行数中等（约 80 行）
- 函数数量中等（4 个函数）

**适合测试**: 中等复杂度代码的复杂度分析和诗歌生成

---

## very_complex.py - 非常复杂代码

**复杂度等级**: 非常复杂 (11-20)

**特点**:
- 包含多个条件分支和嵌套结构
- 有多层嵌套循环
- 包含状态机逻辑
- 包含递归调用
- 代码行数较多（约 200 行）
- 函数数量较多（6 个函数）

**适合测试**: 高复杂度代码的复杂度分析和诗歌生成

---

## 使用示例

```bash
# 分析简单代码
python -m src.cli --file data/examples/simple.py --style tech

# 分析复杂代码
python -m src.cli --file data/examples/complex.py --style romantic

# 分析非常复杂代码
python -m src.cli --file data/examples/very_complex.py --style abstract

# 分析整个示例目录
python -m src.cli --dir data/examples/ --count 3
```

---

## 预期复杂度指标

| 文件 | 圈复杂度 | 代码行数 | 函数数量 |
|------|---------|---------|---------|
| simple.py | 1-5 | 30-40 | 3 |
| complex.py | 6-10 | 70-90 | 4 |
| very_complex.py | 11-20 | 180-220 | 6 |

这些示例代码覆盖了从简单到非常复杂的各种情况，可以全面测试代码复杂度分析工具的功能。