"""
复杂代码示例 - 中等复杂度
用于测试中等复杂度代码的复杂度分析
"""


def calculate(a, b, c):
    """
    计算函数
    包含条件判断和算术运算
    """
    result = a + b

    if result > 0:
        result = result * c
    else:
        result = result / c

    return result


def process_data(data):
    """
    处理数据的函数
    包含循环和条件判断
    """
    processed = []

    for item in data:
        if isinstance(item, (int, float)):
            if item > 0:
                processed.append(item * 2)
            else:
                processed.append(item - 1)
        elif isinstance(item, str):
            processed.append(item.upper())

    return processed


def filter_items(items, condition):
    """
    过滤项目的函数
    包含复杂的条件判断
    """
    filtered = []

    for item in items:
        if condition(item):
            filtered.append(item)

    return filtered


def complex_function(a, b, c, d):
    """
    复杂函数
    包含多个条件分支
    """
    result = a + b

    if result > 0:
        result = result * c
    else:
        result = result / c

    if result > 10:
        result = result - d
    else:
        result = result + d

    return result


# 主程序
if __name__ == "__main__":
    # 测试简单函数
    print("测试简单函数:")
    print(f"calculate(2, 3, 4) = {calculate(2, 3, 4)}")
    print(f"calculate(-2, 3, 4) = {calculate(-2, 3, 4)}")

    # 测试数据处理
    print("\n测试数据处理:")
    data = [1, 2, 3, 4, 5, -1, -2, "hello", "world"]
    processed = process_data(data)
    print(f"原始数据: {data}")
    print(f"处理后的数据: {processed}")

    # 测试过滤
    print("\n测试过滤:")
    items = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    filtered = filter_items(items, lambda x: x > 5)
    print(f"原始数据: {items}")
    print(f"过滤后的数据 (x > 5): {filtered}")

    # 测试复杂函数
    print("\n测试复杂函数:")
    print(f"complex_function(1, 2, 3, 4) = {complex_function(1, 2, 3, 4)}")
    print(f"complex_function(-1, 2, 3, 4) = {complex_function(-1, 2, 3, 4)}")