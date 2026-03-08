"""
简单代码示例 - 低复杂度
用于测试简单代码的复杂度分析
"""


def add(a, b):
    """简单的加法函数"""
    return a + b


def multiply(a, b):
    """简单的乘法函数"""
    return a * b


def greet(name):
    """简单的问候函数"""
    return f"Hello, {name}!"


# 主程序
if __name__ == "__main__":
    result = add(3, 5)
    print(f"3 + 5 = {result}")
    result = multiply(4, 6)
    print(f"4 * 6 = {result}")
    message = greet("World")
    print(message)