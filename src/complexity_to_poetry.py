"""
复杂度到诗歌元素的转换模块
将复杂度指标转换为诗歌元素（隐喻、形容词、数字）
"""

import json
import random
import os


def load_complexity_mapping():
    """
    加载复杂度映射配置

    Returns:
        dict: 复杂度映射配置
    """
    config_path = os.path.join(os.path.dirname(__file__), '..', 'complexity_mapping.json')
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def map_to_elements(metrics, mapping=None):
    """
    将复杂度指标转换为诗歌元素

    Args:
        metrics: 复杂度指标字典
        mapping: 可选的自定义映射配置

    Returns:
        dict: 包含各种诗歌元素的字典
    """
    if mapping is None:
        mapping = load_complexity_mapping()

    elements = {}

    # 圈复杂度映射
    cc_level = metrics.get('cyclomatic_complexity', 1)
    cc_mapping = mapping['cyclomatic_complexity']
    for level, data in cc_mapping.items():
        min_val = data['min']
        max_val = data['max']
        if cc_level >= min_val and (max_val is None or cc_level <= max_val):
            elements['cyclomatic'] = {
                'level': level,
                'adjectives': random.sample(data['poetry_elements']['adjectives'], min(2, len(data['poetry_elements']['adjectives']))),
                'metaphors': random.sample(data['poetry_elements']['metaphors'], min(2, len(data['poetry_elements']['metaphors']))),
                'numbers': data['poetry_elements']['numbers']
            }
            break

    # 代码行数映射
    loc_level = metrics.get('lines_of_code', 1)
    loc_mapping = mapping['lines_of_code']
    for level, data in loc_mapping.items():
        min_val = data['min']
        max_val = data['max']
        if loc_level >= min_val and (max_val is None or loc_level <= max_val):
            elements['lines'] = {
                'level': level,
                'adjectives': random.sample(data['poetry_elements']['adjectives'], min(2, len(data['poetry_elements']['adjectives']))),
                'metaphors': random.sample(data['poetry_elements']['metaphors'], min(2, len(data['poetry_elements']['metaphors']))),
                'numbers': data['poetry_elements']['numbers']
            }
            break

    # 函数数量映射
    func_level = metrics.get('function_count', 1)
    func_mapping = mapping['function_count']
    for level, data in func_mapping.items():
        min_val = data['min']
        max_val = data['max']
        if func_level >= min_val and (max_val is None or func_level <= max_val):
            elements['functions'] = {
                'level': level,
                'adjectives': random.sample(data['poetry_elements']['adjectives'], min(2, len(data['poetry_elements']['adjectives']))),
                'metaphors': random.sample(data['poetry_elements']['metaphors'], min(2, len(data['poetry_elements']['metaphors']))),
                'numbers': data['poetry_elements']['numbers']
            }
            break

    return elements


def generate_poem_structure(elements):
    """
    根据元素生成诗歌结构（行数、分节）

    Args:
        elements: 诗歌元素字典

    Returns:
        dict: 诗歌结构配置
    """
    structure = {
        'lines': 4,
        'stanzas': 1,
        'line_length': 15
    }

    # 根据复杂度调整诗歌结构
    cc_level = elements.get('cyclomatic', {}).get('level', 'simple')
    if cc_level == 'simple':
        structure['lines'] = 4
        structure['line_length'] = 15
    elif cc_level == 'complex':
        structure['lines'] = 6
        structure['line_length'] = 18
    elif cc_level == 'very_complex':
        structure['lines'] = 8
        structure['line_length'] = 20
    elif cc_level == 'extremely_complex':
        structure['lines'] = 12
        structure['line_length'] = 25

    # 根据代码行数调整
    loc_level = elements.get('lines', {}).get('level', 'short')
    if loc_level == 'very_long':
        structure['stanzas'] = 2

    return structure


def compose_poem_text(elements, structure):
    """
    组合诗歌文本

    Args:
        elements: 诗歌元素字典
        structure: 诗歌结构字典

    Returns:
        list: 诗歌行列表
    """
    poem = []

    # 获取元素
    cc_elements = elements.get('cyclomatic', {})
    loc_elements = elements.get('lines', {})
    func_elements = elements.get('functions', {})

    # 生成诗歌行
    for i in range(structure['lines']):
        line = ""

        # 第一行：复杂度隐喻
        if i == 0:
            metaphors = cc_elements.get('metaphors', ['path'])
            adjectives = cc_elements.get('adjectives', ['simple'])
            line = f"{random.choice(metaphors)} {random.choice(adjectives)}"

        # 第二行：代码行数隐喻
        elif i == 1:
            metaphors = loc_elements.get('metaphors', ['verse'])
            adjectives = loc_elements.get('adjectives', ['short'])
            line = f"The {random.choice(adjectives)} {metaphors[0]}"

        # 第三行：函数数量隐喻
        elif i == 2:
            metaphors = func_elements.get('metaphors', ['threads'])
            adjectives = func_elements.get('adjectives', ['few'])
            line = f"With {random.choice(adjectives)} {metaphors[0]}"

        # 第四行及以后：综合描述
        else:
            numbers = cc_elements.get('numbers', ['1'])
            adjectives = cc_elements.get('adjectives', ['elements'])
            line = f"{random.choice(numbers)} {random.choice(adjectives)}"

        poem.append(line)

    return poem


def map_to_elements(metrics, mapping=None):
    """
    将复杂度指标转换为诗歌元素（兼容函数名）

    Args:
        metrics: 复杂度指标字典
        mapping: 可选的自定义映射配置

    Returns:
        dict: 包含各种诗歌元素的字典
    """
    if mapping is None:
        mapping = load_complexity_mapping()

    elements = {}

    # 圈复杂度映射
    cc_level = metrics.get('cyclomatic_complexity', 1)
    cc_mapping = mapping['cyclomatic_complexity']
    for level, data in cc_mapping.items():
        min_val = data['min']
        max_val = data['max']
        if cc_level >= min_val and (max_val is None or cc_level <= max_val):
            elements['cyclomatic'] = {
                'level': level,
                'adjectives': random.sample(data['poetry_elements']['adjectives'], min(2, len(data['poetry_elements']['adjectives']))),
                'metaphors': random.sample(data['poetry_elements']['metaphors'], min(2, len(data['poetry_elements']['metaphors']))),
                'numbers': data['poetry_elements']['numbers']
            }
            break

    # 代码行数映射
    loc_level = metrics.get('lines_of_code', 1)
    loc_mapping = mapping['lines_of_code']
    for level, data in loc_mapping.items():
        min_val = data['min']
        max_val = data['max']
        if loc_level >= min_val and (max_val is None or loc_level <= max_val):
            elements['lines'] = {
                'level': level,
                'adjectives': random.sample(data['poetry_elements']['adjectives'], min(2, len(data['poetry_elements']['adjectives']))),
                'metaphors': random.sample(data['poetry_elements']['metaphors'], min(2, len(data['poetry_elements']['metaphors']))),
                'numbers': data['poetry_elements']['numbers']
            }
            break

    # 函数数量映射
    func_level = metrics.get('function_count', 1)
    func_mapping = mapping['function_count']
    for level, data in func_mapping.items():
        min_val = data['min']
        max_val = data['max']
        if func_level >= min_val and (max_val is None or func_level <= max_val):
            elements['functions'] = {
                'level': level,
                'adjectives': random.sample(data['poetry_elements']['adjectives'], min(2, len(data['poetry_elements']['adjectives']))),
                'metaphors': random.sample(data['poetry_elements']['metaphors'], min(2, len(data['poetry_elements']['metaphors']))),
                'numbers': data['poetry_elements']['numbers']
            }
            break

    return elements


if __name__ == "__main__":
    # 测试映射函数
    test_metrics = {
        'cyclomatic_complexity': 7,
        'lines_of_code': 150,
        'function_count': 5
    }

    elements = map_to_elements(test_metrics)
    print("测试复杂度到诗歌元素转换:")
    print(f"  圈复杂度: {test_metrics['cyclomatic_complexity']}")
    print(f"  代码行数: {test_metrics['lines_of_code']}")
    print(f"  函数数量: {test_metrics['function_count']}")
    print("\n诗歌元素:")
    print(f"  圈复杂度: {elements['cyclomatic']['level']}")
    print(f"  代码行数: {elements['lines']['level']}")
    print(f"  函数数量: {elements['functions']['level']}")
    print(f"  隐喻: {elements['cyclomatic']['metaphors']}")
    print(f"  形容词: {elements['cyclomatic']['adjectives']}")