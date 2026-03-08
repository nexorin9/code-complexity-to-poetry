"""
复杂度指标映射规则模块
将复杂度指标转换为诗歌元素
"""

# 圈复杂度映射
CyclomaticComplexityMapping = {
    "simple": (1, 5),
    "complex": (6, 10),
    "very_complex": (11, 20),
    "extremely_complex": (21, float('inf'))
}

# 代码行数映射
LinesOfCodeMapping = {
    "short": (1, 50),
    "medium": (51, 200),
    "long": (201, 500),
    "very_long": (501, float('inf'))
}

# 函数数量映射
FunctionCountMapping = {
    "few": (1, 3),
    "medium": (4, 10),
    "many": (11, 30),
    "very_many": (31, float('inf'))
}


def get_cyclomatic_complexity_level(complexity):
    """
    获取圈复杂度等级

    Args:
        complexity: 圈复杂度数值

    Returns:
        str: 复杂度等级（simple, complex, very_complex, extremely_complex）
    """
    for level, (min_val, max_val) in CyclomaticComplexityMapping.items():
        if min_val <= complexity <= max_val:
            return level
    return "extremely_complex"


def get_lines_of_code_level(lines):
    """
    获取代码行数等级

    Args:
        lines: 代码行数

    Returns:
        str: 行数等级（short, medium, long, very_long）
    """
    for level, (min_val, max_val) in LinesOfCodeMapping.items():
        if min_val <= lines <= max_val:
            return level
    return "very_long"


def get_function_count_level(count):
    """
    获取函数数量等级

    Args:
        count: 函数数量

    Returns:
        str: 函数数量等级（few, medium, many, very_many）
    """
    for level, (min_val, max_val) in FunctionCountMapping.items():
        if min_val <= count <= max_val:
            return level
    return "very_many"


def get_poetry_elements(metrics):
    """
    根据复杂度指标获取诗歌元素

    Args:
        metrics: 复杂度指标字典，包含：
            - cyclomatic_complexity: 圈复杂度
            - lines_of_code: 代码行数
            - function_count: 函数数量

    Returns:
        dict: 包含各种诗歌元素的字典
    """
    elements = {
        "complexity_level": get_cyclomatic_complexity_level(metrics["cyclomatic_complexity"]),
        "lines_level": get_lines_of_code_level(metrics["lines_of_code"]),
        "function_level": get_function_count_level(metrics["function_count"])
    }

    return elements


if __name__ == "__main__":
    # 测试映射函数
    test_metrics = {
        "cyclomatic_complexity": 7,
        "lines_of_code": 150,
        "function_count": 5
    }

    elements = get_poetry_elements(test_metrics)
    print("测试复杂度指标:")
    print(f"  圈复杂度: {test_metrics['cyclomatic_complexity']} -> {elements['complexity_level']}")
    print(f"  代码行数: {test_metrics['lines_of_code']} -> {elements['lines_level']}")
    print(f"  函数数量: {test_metrics['function_count']} -> {elements['function_level']}")