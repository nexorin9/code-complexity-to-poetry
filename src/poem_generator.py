"""
诗歌生成引擎
使用规则引擎或模板生成诗歌内容
"""

import json
import os
import random
from typing import List, Dict, Optional
from complexity_to_poetry import map_to_elements, generate_poem_structure, compose_poem_text
import random

def compose_chinese_poem(elements, structure):
    """
    组合中文诗歌文本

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

    # 中文诗歌元素字典
    adjectives = {
        "simple": ["简单", "清晰", "简洁", "优雅"],
        "complex": ["复杂", "精巧", "层次丰富", "多面"],
        "very_complex": ["非常复杂", "深度嵌套", "精妙", "密集"],
        "extremely_complex": ["极其复杂", "混乱", "压倒性", "无限"]
    }

    metaphors = {
        "simple": ["道路", "河流", "微风"],
        "complex": ["迷宫", "编织图案", "嵌套深度"],
        "very_complex": ["迷宫", "森林", "连接网络", "建筑奇迹"],
        "extremely_complex": ["宇宙", "星系", "宇宙", "无限复杂"]
    }

    loc_adjectives = {
        "short": ["简短", "精炼", "简洁", "紧凑"],
        "medium": ["中等长度", "适中", "充实", "平衡"],
        "long": ["长", "广泛", "详细", "全面"],
        "very_long": ["非常长", "广泛", "宏大", "壮丽"]
    }

    loc_metaphors = {
        "short": ["短诗", "简短笔记", "快速浏览"],
        "medium": ["歌曲", "叙事", "故事", "段落"],
        "long": ["史诗", "传说", "旅程", "探险"],
        "very_long": ["巨著", "百科全书", "宇宙", "多元宇宙"]
    }

    func_adjectives = {
        "few": ["少量", "最少", "简单", "专注"],
        "medium": ["适度数量", "几个", "多个", "多样"],
        "many": ["许多", "大量", "丰富", "充足"],
        "very_many": ["非常多", "广泛", "广阔", "巨大"]
    }

    func_metaphors = {
        "few": ["单一线程", "一条路径", "聚焦光束"],
        "medium": ["管弦乐队", "合奏", "路径集合"],
        "many": ["洪水", "溪流", "函数之河", "网络"],
        "very_many": ["海洋", "函数之海", "星系", "星座"]
    }

    numbers = {
        "simple": ["1", "2", "3", "4", "5"],
        "complex": ["6", "7", "8", "9", "10"],
        "very_complex": ["11", "12", "13", "14", "15", "16", "17", "18", "19", "20"],
        "extremely_complex": ["21", "50", "100", "∞"]
    }

    # 生成诗歌行
    for i in range(structure['lines']):
        line = ""

        # 第一行：复杂度隐喻
        if i == 0:
            level = cc_elements.get('level', 'simple')
            metaphors_list = metaphors.get(level, metaphors['simple'])
            adjectives_list = adjectives.get(level, adjectives['simple'])
            line = f"{random.choice(adjectives_list)} {random.choice(metaphors_list)}"

        # 第二行：代码行数隐喻
        elif i == 1:
            level = loc_elements.get('level', 'short')
            metaphors_list = loc_metaphors.get(level, loc_metaphors['short'])
            adjectives_list = loc_adjectives.get(level, loc_adjectives['short'])
            line = f"这 {random.choice(adjectives_list)} {metaphors_list[0]}"

        # 第三行：函数数量隐喻
        elif i == 2:
            level = func_elements.get('level', 'few')
            metaphors_list = func_metaphors.get(level, func_metaphors['few'])
            adjectives_list = func_adjectives.get(level, func_adjectives['few'])
            line = f"带有 {random.choice(adjectives_list)} {metaphors_list[0]}"

        # 第四行及以后：综合描述
        else:
            level = cc_elements.get('level', 'simple')
            numbers_list = numbers.get(level, numbers['simple'])
            adjectives_list = adjectives.get(level, adjectives['simple'])
            line = f"{random.choice(numbers_list)} {random.choice(adjectives_list)}元素"

        poem.append(line)

    return poem


class PoemGenerator:
    """诗歌生成器类"""

    def __init__(self, style: str = "tech", language: str = "en"):
        """
        初始化诗歌生成器

        Args:
            style: 诗歌风格（tech, romantic, abstract, haiku）
            language: 语言（en, zh）
        """
        self.style = style
        self.language = language
        self.templates = self._load_templates()

    def _load_templates(self) -> Dict[str, str]:
        """
        加载诗歌模板

        Returns:
            dict: 模板字典
        """
        templates_dir = os.path.join(os.path.dirname(__file__), '..', 'templates')

        templates = {
            'tech': self._load_template(templates_dir, 'tech.poem.txt'),
            'romantic': self._load_template(templates_dir, 'romantic.poem.txt'),
            'abstract': self._load_template(templates_dir, 'abstract.poem.txt'),
            'haiku': self._load_template(templates_dir, 'haiku.poem.txt')
        }

        # 中文模板
        if self.language == 'zh':
            templates['tech'] = self._load_template(templates_dir, 'zh.poem.txt')

        return templates

    def _load_template(self, templates_dir: str, filename: str) -> str:
        """
        加载单个模板文件

        Args:
            templates_dir: 模板目录
            filename: 模板文件名

        Returns:
            str: 模板内容
        """
        filepath = os.path.join(templates_dir, filename)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            # 如果是中文模板，提取 TEMPLATE 字符串
            if self.language == 'zh' and filename == 'zh.poem.txt':
                # 提取 TEMPLATE 字符串
                import re
                match = re.search(r'TEMPLATE = """(.+?)"""', content, re.DOTALL)
                if match:
                    return match.group(1)

            return content
        return self._get_default_template(filename)

    def _get_default_template(self, filename: str) -> str:
        """
        获取默认模板

        Args:
            filename: 模板文件名

        Returns:
            str: 默认模板内容
        """
        if filename == 'tech.poem.txt':
            return """{title}
{line1}
{line2}
{line3}
{line4}

{line5}
{line6}
{line7}
{line8}

{line9}
{line10}
{line11}
{line12}"""
        elif filename == 'romantic.poem.txt':
            return """{title}
{line1}
{line2}
{line3}
{line4}

{line5}
{line6}
{line7}
{line8}

{line9}
{line10}
{line11}
{line12}"""
        elif filename == 'abstract.poem.txt':
            return """{title}
{line1}
{line2}
{line3}

{line4}
{line5}
{line6}

{line7}
{line8}
{line9}"""
        elif filename == 'haiku.poem.txt':
            return """{title}
{line1}
{line2}
{line3}"""
        else:
            return """{title}
{line1}
{line2}
{line3}
{line4}"""

    def generate_poem(self, elements: Dict, structure: Dict) -> str:
        """
        根据元素和结构生成诗歌

        Args:
            elements: 诗歌元素字典
            structure: 诗歌结构字典

        Returns:
            str: 生成的诗歌
        """
        # 中文使用单独的生成逻辑
        if self.language == 'zh':
            poem_lines = compose_chinese_poem(elements, structure)
        else:
            poem_lines = compose_poem_text(elements, structure)

        # 根据风格调整诗歌
        if self.style == 'haiku':
            poem_lines = poem_lines[:3]
        elif self.style == 'abstract':
            poem_lines = poem_lines[:9]

        # 获取标题
        title = self._generate_title(elements)

        # 填充模板
        template = self.templates.get(self.style, self.templates['tech'])
        poem = template.format(
            title=title,
            line1=poem_lines[0] if len(poem_lines) > 0 else "",
            line2=poem_lines[1] if len(poem_lines) > 1 else "",
            line3=poem_lines[2] if len(poem_lines) > 2 else "",
            line4=poem_lines[3] if len(poem_lines) > 3 else "",
            line5=poem_lines[4] if len(poem_lines) > 4 else "",
            line6=poem_lines[5] if len(poem_lines) > 5 else "",
            line7=poem_lines[6] if len(poem_lines) > 6 else "",
            line8=poem_lines[7] if len(poem_lines) > 7 else "",
            line9=poem_lines[8] if len(poem_lines) > 8 else "",
            line10=poem_lines[9] if len(poem_lines) > 9 else "",
            line11=poem_lines[10] if len(poem_lines) > 10 else "",
            line12=poem_lines[11] if len(poem_lines) > 11 else ""
        )

        return poem

    def _generate_title(self, elements: Dict) -> str:
        """
        生成诗歌标题

        Args:
            elements: 诗歌元素字典

        Returns:
            str: 标题
        """
        cc_level = elements.get('cyclomatic', {}).get('level', 'simple')
        loc_level = elements.get('lines', {}).get('level', 'short')

        titles = {
            'tech': {
                'simple': "Code Simplicity",
                'complex': "Code Complexity",
                'very_complex': "Code Complexity",
                'extremely_complex': "Code Complexity"
            },
            'romantic': {
                'simple': "Simple Code",
                'complex': "Complex Code",
                'very_complex': "Complex Code",
                'extremely_complex': "Complex Code"
            },
            'abstract': {
                'simple': "Simplicity",
                'complex': "Complexity",
                'very_complex': "Complexity",
                'extremely_complex': "Complexity"
            },
            'haiku': {
                'simple': "Simple Code",
                'complex': "Complex Code",
                'very_complex': "Complex Code",
                'extremely_complex': "Complex Code"
            }
        }

        return titles.get(self.style, {}).get(cc_level, "Code Analysis")

    def generate_multiple_poems(self, metrics_list: List[Dict], count: int = 1) -> List[str]:
        """
        生成多首诗歌

        Args:
            metrics_list: 复杂度指标列表
            count: 要生成的诗歌数量

        Returns:
            list: 生成的诗歌列表
        """
        poems = []

        for i in range(count):
            metrics = metrics_list[i % len(metrics_list)]
            elements = map_to_elements(metrics)
            structure = generate_poem_structure(elements)
            poem = self.generate_poem(elements, structure)
            poems.append(poem)

        return poems


def generate_poem(elements: Dict, structure: Dict, style: str = "tech") -> str:
    """
    生成诗歌的函数式接口

    Args:
        elements: 诗歌元素字典
        structure: 诗歌结构字典
        style: 诗歌风格

    Returns:
        str: 生成的诗歌
    """
    generator = PoemGenerator(style=style)
    return generator.generate_poem(elements, structure)


def generate_multiple_poems(metrics_list: List[Dict], count: int = 1, style: str = "tech") -> List[str]:
    """
    生成多首诗歌的函数式接口

    Args:
        metrics_list: 复杂度指标列表
        count: 要生成的诗歌数量
        style: 诗歌风格

    Returns:
        list: 生成的诗歌列表
    """
    generator = PoemGenerator(style=style)
    return generator.generate_multiple_poems(metrics_list, count)


if __name__ == "__main__":
    # 测试诗歌生成器
    test_metrics = {
        'cyclomatic_complexity': 7,
        'lines_of_code': 150,
        'function_count': 5
    }

    elements = map_to_elements(test_metrics)
    structure = generate_poem_structure(elements)

    generator = PoemGenerator(style="tech")
    poem = generator.generate_poem(elements, structure)

    print("生成的诗歌:")
    print(poem)