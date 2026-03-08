"""
代码诗歌生成器
将代码片段嵌入到诗歌中，生成带有代码引用的诗歌
"""

import random
import os
from typing import Dict, List
from pathlib import Path

from code_fragment_extractor import extract_code_fragments
from complexity_to_poetry import map_to_elements, generate_poem_structure
from poem_generator import PoemGenerator


class CodePoemGenerator:
    """代码诗歌生成器"""

    def __init__(self, style: str = "tech", language: str = "en"):
        """
        初始化代码诗歌生成器

        Args:
            style: 诗歌风格
            language: 语言（en, zh）
        """
        self.style = style
        self.language = language
        self.generator = PoemGenerator(style=style, language=language)

    def generate_code_poem(self, filepath: str, elements: Dict, structure: Dict) -> str:
        """
        生成带有代码引用的诗歌

        Args:
            filepath: Python 文件路径
            elements: 复杂度元素字典
            structure: 诗歌结构字典

        Returns:
            str: 生成的代码诗歌
        """
        # 提取代码片段
        fragments = extract_code_fragments(filepath)

        # 生成基础诗歌
        poem = self.generator.generate_poem(elements, structure)

        # 嵌入代码片段引用
        poem_with_code = self._embed_code_fragments(poem, fragments)

        return poem_with_code

    def _embed_code_fragments(self, poem: str, fragments: Dict) -> str:
        """
        在诗歌中嵌入代码片段引用

        Args:
            poem: 基础诗歌
            fragments: 代码片段字典

        Returns:
            str: 嵌入代码引用的诗歌
        """
        # 获取诗歌行
        lines = [line for line in poem.split('\n') if line.strip()]

        # 根据复杂度选择要嵌入的代码片段
        code_references = self._select_code_references(fragments)

        # 在诗歌中插入代码引用
        result_lines = []
        for i, line in enumerate(lines):
            result_lines.append(line)

            # 在第 2、4、6 行后插入代码引用
            if (i + 1) in [2, 4, 6] and code_references:
                ref = code_references.pop(0)
                result_lines.append(f"[代码引用: {ref['name']}]")
                result_lines.append(f"行 {ref['line_number']}: {ref['snippet']}")

        return '\n'.join(result_lines)

    def _select_code_references(self, fragments: Dict) -> List[Dict]:
        """
        选择要嵌入的代码片段

        Args:
            fragments: 代码片段字典

        Returns:
            list: 选中的代码片段列表
        """
        references = []

        # 根据复杂度选择不同类型的片段
        cc_level = fragments.get('complex_functions', [])

        if cc_level:
            # 优先选择复杂函数
            references = cc_level[:3]
        else:
            # 否则选择所有函数
            functions = fragments.get('functions', [])
            references = functions[:3]

        # 如果没有函数，选择类
        if not references:
            classes = fragments.get('classes', [])
            references = classes[:2]

        # 如果还没有，选择长行代码
        if not references:
            long_lines = fragments.get('long_lines', [])
            references = long_lines[:2]

        # 如果还没有，选择导入
        if not references:
            imports = fragments.get('imports', [])
            references = imports[:2]

        # 格式化片段信息
        formatted_refs = []
        for ref in references:
            if 'name' in ref and 'line_number' in ref:
                snippet = self._get_snippet(ref)
                formatted_refs.append({
                    'name': ref['name'],
                    'line_number': ref['line_number'],
                    'snippet': snippet
                })

        return formatted_refs

    def _get_snippet(self, ref: Dict) -> str:
        """
        获取代码片段

        Args:
            ref: 代码引用字典

        Returns:
            str: 代码片段
        """
        if 'end_lineno' in ref and 'end_lineno' > ref['line_number']:
            # 获取多行片段
            try:
                with open(self.filepath, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    snippet = ''.join(lines[ref['line_number'] - 1:ref['end_lineno']])
                    # 截断过长的片段
                    if len(snippet) > 50:
                        snippet = snippet[:50] + '...'
                    return snippet
            except Exception:
                return '...'
        else:
            # 单行片段
            try:
                with open(self.filepath, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    line = lines[ref['line_number'] - 1].rstrip()
                    return line[:50] if len(line) > 50 else line
            except Exception:
                return '...'

    def generate_multiple_code_poems(self, filepath: str, metrics_list: List[Dict], count: int = 1) -> List[str]:
        """
        生成多个带有代码引用的诗歌

        Args:
            filepath: Python 文件路径
            metrics_list: 复杂度指标列表
            count: 生成数量

        Returns:
            list: 生成的代码诗歌列表
        """
        poems = []
        for i in range(count):
            metrics = metrics_list[i % len(metrics_list)]
            elements = map_to_elements(metrics)
            structure = generate_poem_structure(elements)
            poem = self.generate_code_poem(filepath, elements, structure)
            poems.append(poem)
        return poems


def generate_code_poem(filepath: str, style: str = "tech", language: str = "en", count: int = 1) -> List[str]:
    """
    生成代码诗歌（函数接口）

    Args:
        filepath: Python 文件路径
        style: 诗歌风格
        language: 语言
        count: 生成数量

    Returns:
        list: 生成的代码诗歌列表
    """
    generator = CodePoemGenerator(style=style, language=language)

    # 分析复杂度
    from complexity_analyzer import analyze_complexity
    metrics = analyze_complexity(filepath)

    # 生成诗歌
    poems = generator.generate_multiple_code_poems(filepath, [metrics], count)

    return poems


if __name__ == "__main__":
    # 测试代码诗歌生成
    test_file = "../data/examples/simple.py"

    if not os.path.exists(test_file):
        print(f"测试文件不存在: {test_file}")
    else:
        try:
            poems = generate_code_poem(test_file, style='tech', language='en', count=1)

            print("代码诗歌生成结果:")
            for i, poem in enumerate(poems, 1):
                print(f"\n[诗歌 {i}]")
                print(poem)

        except Exception as e:
            print(f"生成失败: {e}")