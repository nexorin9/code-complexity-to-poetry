"""
代码复杂度分析工具
使用 radon 库分析 Python 代码复杂度指标
"""

import os
import ast
from radon.complexity import cc_visit
from radon.metrics import mi_visit
from radon.raw import analyze


def analyze_complexity(filepath):
    """
    分析单个文件的复杂度指标

    Args:
        filepath: Python 文件路径

    Returns:
        dict: 包含复杂度指标的字典
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"文件不存在: {filepath}")

    if not filepath.endswith('.py'):
        raise ValueError("只能分析 Python 文件")

    # 读取文件内容
    with open(filepath, 'r', encoding='utf-8') as f:
        code = f.read()

    # 使用 radon 分析代码
    try:
        cc_results = cc_visit(code)
    except Exception as e:
        raise ValueError(f"无法分析代码复杂度: {e}")

    # 计算圈复杂度
    if cc_results:
        cyclomatic_complexity = sum(item.complexity for item in cc_results)
    else:
        cyclomatic_complexity = 1  # 空文件或只有表达式的复杂度为 1

    # 计算代码行数
    lines_of_code = len(code.split('\n'))

    # 计算函数数量
    function_count = 0
    try:
        tree = ast.parse(code)
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                function_count += 1
    except SyntaxError:
        pass

    metrics = {
        'cyclomatic_complexity': cyclomatic_complexity,
        'lines_of_code': lines_of_code,
        'function_count': function_count
    }

    return metrics


def analyze_directory(directory, max_depth=3):
    """
    递归分析目录下所有 Python 文件

    Args:
        directory: 要分析的目录路径
        max_depth: 最大递归深度（防止无限递归）

    Returns:
        list: 包含所有文件分析结果的列表，每个结果是一个字典：
            {
                'filepath': 文件路径,
                'filename': 文件名,
                'metrics': 复杂度指标字典
            }
    """
    results = []

    if not os.path.isdir(directory):
        raise ValueError(f"目录不存在: {directory}")

    for root, _, files in os.walk(directory):
        # 检查深度
        depth = root[len(directory):].count(os.sep)
        if depth > max_depth:
            continue

        for filename in files:
            if filename.endswith('.py'):
                filepath = os.path.join(root, filename)

                try:
                    metrics = analyze_complexity(filepath)
                    result = {
                        'filepath': filepath,
                        'filename': filename,
                        'metrics': metrics
                    }
                    results.append(result)
                except Exception as e:
                    # 跳过无法分析的文件
                    continue

    return results


if __name__ == "__main__":
    # 测试分析器
    import sys

    if len(sys.argv) > 1:
        filepath = sys.argv[1]
    else:
        filepath = "examples/simple.py"

    print(f"分析文件: {filepath}")

    try:
        metrics = analyze_complexity(filepath)
        print("\n复杂度指标:")
        print(f"  圈复杂度: {metrics['cyclomatic_complexity']}")
        print(f"  代码行数: {metrics['lines_of_code']}")
        print(f"  函数数量: {metrics['function_count']}")
    except Exception as e:
        print(f"错误: {e}")