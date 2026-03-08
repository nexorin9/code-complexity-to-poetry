"""
非常复杂代码示例 - 高复杂度
用于测试高复杂度代码的复杂度分析
"""


def complex_algorithm(a, b, c, d, e, f, g, h, i, j):
    """
    复杂算法函数
    包含多个条件分支和嵌套结构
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

    if result > 20:
        result = result * e
    else:
        result = result / e

    if result > 30:
        result = result - f
    else:
        result = result + f

    if result > 40:
        result = result * g
    else:
        result = result / g

    if result > 50:
        result = result - h
    else:
        result = result + h

    if result > 60:
        result = result * i
    else:
        result = result / i

    if result > 70:
        result = result - j
    else:
        result = result + j

    return result


def nested_loop_processor(data):
    """
    嵌套循环处理器
    包含多层嵌套循环和条件判断
    """
    processed = []

    for i in range(len(data)):
        if i % 2 == 0:
            for j in range(len(data)):
                if j % 2 == 1:
                    if data[i] > 0:
                        if data[j] > 0:
                            processed.append(data[i] * data[j])
                        else:
                            processed.append(data[i] + data[j])
                    else:
                        if data[j] > 0:
                            processed.append(data[i] - data[j])
                        else:
                            processed.append(data[i] * data[j])

    return processed


def state_machine_processor():
    """
    状态机处理器
    包含多个状态和复杂的转换逻辑
    """
    states = ["INIT", "READING", "PROCESSING", "VALIDATING", "COMPLETED"]
    current_state = "INIT"
    results = []

    while current_state != "COMPLETED":
        if current_state == "INIT":
            current_state = "READING"
            results.append(("INIT", "开始读取数据"))

        elif current_state == "READING":
            if len(results) > 0:
                current_state = "PROCESSING"
            else:
                results.append(("READING", "等待数据"))
            results.append(("READING", "读取数据"))

        elif current_state == "PROCESSING":
            if len(results) > 5:
                current_state = "VALIDATING"
            else:
                results.append(("PROCESSING", "处理数据"))
            results.append(("PROCESSING", "处理数据"))

        elif current_state == "VALIDATING":
            if len(results) > 10:
                current_state = "COMPLETED"
            else:
                results.append(("VALIDATING", "验证数据"))
            results.append(("VALIDATING", "验证数据"))

        elif current_state == "COMPLETED":
            results.append(("COMPLETED", "处理完成"))
            break

    return results


def multi_condition_filter(items):
    """
    多条件过滤器
    包含多个复杂的条件判断
    """
    filtered = []

    for item in items:
        if item is not None:
            if isinstance(item, (int, float)):
                if item > 0:
                    if item < 100:
                        if item % 2 == 0:
                            filtered.append(item)
                        else:
                            filtered.append(item)
                    else:
                        filtered.append(item)
                else:
                    if item < -100:
                        if item % 2 == 0:
                            filtered.append(item)
                        else:
                            filtered.append(item)
                    else:
                        filtered.append(item)
            elif isinstance(item, str):
                if len(item) > 5:
                    if len(item) < 20:
                        if item.isalpha():
                            filtered.append(item)
                        else:
                            filtered.append(item)
                    else:
                        filtered.append(item)
                else:
                    filtered.append(item)

    return filtered


def recursive_calculator(n):
    """
    递归计算器
    包含递归调用
    """
    if n <= 1:
        return 1
    elif n == 2:
        return 2
    elif n % 2 == 0:
        return recursive_calculator(n - 1) + recursive_calculator(n - 2)
    else:
        return recursive_calculator(n - 1) * recursive_calculator(n - 2)


def exception_handler(data):
    """
    异常处理器
    包含多层异常处理
    """
    results = []

    for item in data:
        try:
            if isinstance(item, (int, float)):
                if item > 0:
                    result = item ** 2
                else:
                    result = item ** 0.5
            elif isinstance(item, str):
                result = int(item)
            else:
                result = 0

            results.append(("SUCCESS", item, result))

        except ValueError as e:
            results.append(("ERROR", item, str(e)))

        except TypeError as e:
            results.append(("ERROR", item, str(e)))

        except Exception as e:
            results.append(("ERROR", item, str(e)))

    return results


# 主程序
if __name__ == "__main__":
    # 测试复杂算法
    print("测试复杂算法:")
    print(f"complex_algorithm(1, 2, 3, 4, 5, 6, 7, 8, 9, 10) = {complex_algorithm(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)}")

    # 测试嵌套循环
    print("\n测试嵌套循环:")
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    processed = nested_loop_processor(data)
    print(f"原始数据: {data}")
    print(f"处理后的数据: {processed}")

    # 测试状态机
    print("\n测试状态机:")
    results = state_machine_processor()
    for state, action in results:
        print(f"{state}: {action}")

    # 测试多条件过滤
    print("\n测试多条件过滤:")
    items = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
             21, 22, 23, 24, 25, 26, 27, 28, 29, 30, "hello", "world", 50, -50, None]
    filtered = multi_condition_filter(items)
    print(f"原始数据: {len(items)} 个元素")
    print(f"过滤后的数据: {len(filtered)} 个元素")

    # 测试递归计算
    print("\n测试递归计算:")
    print(f"recursive_calculator(10) = {recursive_calculator(10)}")

    # 测试异常处理
    print("\n测试异常处理:")
    data = [1, 2, "3", "hello", 4.5, None, "25", 6, "abc"]
    results = exception_handler(data)
    for status, item, result in results:
        print(f"{status}: {item} -> {result}")