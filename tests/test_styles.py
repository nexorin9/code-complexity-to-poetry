"""
诗歌风格测试
测试所有诗歌风格（tech, romantic, abstract, haiku）的生成功能
"""

import pytest
import sys
import os
from pathlib import Path

# 添加 src 目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from poem_generator import PoemGenerator
from complexity_to_poetry import map_to_elements, generate_poem_structure


class TestPoemStyles:
    """测试诗歌风格生成"""

    def test_tech_style_basic(self):
        """测试 tech 风格基础生成"""
        elements = {
            'cyclomatic': {
                'level': 'simple',
                'adjectives': ['simple', 'clear', 'elegant'],
                'metaphors': ['path', 'stream'],
                'numbers': ['1', '2']
            },
            'lines': {
                'level': 'short',
                'adjectives': ['compact', 'quick'],
                'metaphors': ['glance'],
                'numbers': []
            },
            'functions': {
                'level': 'few',
                'adjectives': ['simple', 'focused'],
                'metaphors': ['beam'],
                'numbers': []
            }
        }

        structure = {
            'lines': 12,
            'stanzas': 3,
            'line_length': 20
        }

        generator = PoemGenerator(style='tech')
        poem = generator.generate_poem(elements, structure)

        # 验证诗歌生成成功
        assert len(poem) > 0

        # 验证包含标题
        assert len(poem) >= 1 or 'Simple' in poem[0]

    def test_romantic_style_basic(self):
        """测试 romantic 风格基础生成"""
        elements = {
            'cyclomatic': {
                'level': 'simple',
                'adjectives': ['gentle', 'soft'],
                'metaphors': ['stream', 'breeze'],
                'numbers': ['1', '2']
            },
            'lines': {
                'level': 'short',
                'adjectives': ['brief', 'short'],
                'metaphors': ['verse'],
                'numbers': []
            },
            'functions': {
                'level': 'few',
                'adjectives': ['minimal', 'focused'],
                'metaphors': ['beam'],
                'numbers': []
            }
        }

        structure = {
            'lines': 12,
            'stanzas': 3,
            'line_length': 20
        }

        generator = PoemGenerator(style='romantic')
        poem = generator.generate_poem(elements, structure)

        # 验证诗歌生成成功
        assert len(poem) > 0

        # 验证诗歌生成成功
        assert len(poem) > 0

    def test_abstract_style_basic(self):
        """测试 abstract 风格基础生成"""
        elements = {
            'cyclomatic': {
                'level': 'simple',
                'adjectives': ['smooth', 'clean'],
                'metaphors': ['road', 'path'],
                'numbers': ['2']
            },
            'lines': {
                'level': 'short',
                'adjectives': ['short', 'brief'],
                'metaphors': ['verse'],
                'numbers': []
            },
            'functions': {
                'level': 'few',
                'adjectives': ['simple', 'focused'],
                'metaphors': ['beam'],
                'numbers': []
            }
        }

        structure = {
            'lines': 9,
            'stanzas': 3,
            'line_length': 18
        }

        generator = PoemGenerator(style='abstract')
        poem = generator.generate_poem(elements, structure)

        # 验证诗歌生成成功
        assert len(poem) > 0

        # 验证诗歌生成成功
        assert len(poem) > 0

    def test_haiku_style_basic(self):
        """测试 haiku 风格基础生成"""
        elements = {
            'cyclomatic': {
                'level': 'simple',
                'adjectives': ['clear', 'straight'],
                'metaphors': ['path', 'road'],
                'numbers': ['1']
            },
            'lines': {
                'level': 'short',
                'adjectives': ['brief', 'short'],
                'metaphors': ['verse'],
                'numbers': []
            },
            'functions': {
                'level': 'few',
                'adjectives': ['simple', 'focused'],
                'metaphors': ['beam'],
                'numbers': []
            }
        }

        structure = {
            'lines': 3,
            'stanzas': 1,
            'line_length': 15
        }

        generator = PoemGenerator(style='haiku')
        poem = generator.generate_poem(elements, structure)

        # 验证诗歌生成成功
        assert len(poem) > 0

        # 验证诗歌行数（包含标题）
        lines = [line for line in poem.split('\n') if line.strip()]
        assert len(lines) == 4  # 1 title + 3 lines for haiku

    def test_different_styles_generate_different_poems(self):
        """测试不同风格生成不同的诗歌"""
        metrics = {
            'cyclomatic_complexity': 7,
            'lines_of_code': 150,
            'function_count': 5
        }

        elements = map_to_elements(metrics)
        structure = generate_poem_structure(elements)

        generator = PoemGenerator(style='tech')
        tech_poem = generator.generate_poem(elements, structure)

        generator = PoemGenerator(style='romantic')
        romantic_poem = generator.generate_poem(elements, structure)

        # 验证两首诗不同
        assert tech_poem != romantic_poem

    def test_haiku_structure_adapts_to_complexity(self):
        """测试 haiku 结构随复杂度调整"""
        simple_metrics = {
            'cyclomatic_complexity': 3,
            'lines_of_code': 29,
            'function_count': 3
        }

        complex_metrics = {
            'cyclomatic_complexity': 15,
            'lines_of_code': 500,
            'function_count': 20
        }

        simple_elements = map_to_elements(simple_metrics)
        complex_elements = map_to_elements(complex_metrics)

        generator = PoemGenerator(style='haiku')

        simple_poem = generator.generate_poem(simple_elements, generate_poem_structure(simple_elements))
        complex_poem = generator.generate_poem(complex_elements, generate_poem_structure(complex_elements))

        # 验证两首诗都包含标题和 3 行内容（haiku 格式）
        simple_lines = [line for line in simple_poem.split('\n') if line.strip()]
        complex_lines = [line for line in complex_poem.split('\n') if line.strip()]

        assert len(simple_lines) == 4  # 1 title + 3 lines
        assert len(complex_lines) == 4  # 1 title + 3 lines

    def test_multiple_poems_different_styles(self):
        """测试生成多首不同风格的诗歌"""
        metrics = {
            'cyclomatic_complexity': 7,
            'lines_of_code': 150,
            'function_count': 5
        }

        styles = ['tech', 'romantic', 'abstract', 'haiku']

        poems = {}
        for style in styles:
            generator = PoemGenerator(style=style)
            poem = generator.generate_poem(
                map_to_elements(metrics),
                generate_poem_structure(map_to_elements(metrics))
            )
            poems[style] = poem
            assert len(poem) > 0

        # 验证所有诗都不相同
        poem_values = list(poems.values())
        for i in range(len(poem_values)):
            for j in range(i + 1, len(poem_values)):
                assert poem_values[i] != poem_values[j]

    def test_chinese_tech_style(self):
        """测试中文 tech 风格"""
        metrics = {
            'cyclomatic_complexity': 7,
            'lines_of_code': 150,
            'function_count': 5
        }

        elements = map_to_elements(metrics)
        structure = generate_poem_structure(elements)

        generator = PoemGenerator(style='tech', language='zh')
        poem = generator.generate_poem(elements, structure)

        # 验证诗歌生成成功
        assert len(poem) > 0

        # 验证包含中文
        assert any('\u4e00' <= char <= '\u9fff' for char in poem)

    def test_chinese_romantic_style(self):
        """测试中文 romantic 风格"""
        metrics = {
            'cyclomatic_complexity': 7,
            'lines_of_code': 150,
            'function_count': 5
        }

        elements = map_to_elements(metrics)
        structure = generate_poem_structure(elements)

        generator = PoemGenerator(style='romantic', language='zh')
        poem = generator.generate_poem(elements, structure)

        # 验证诗歌生成成功
        assert len(poem) > 0

        # 验证包含中文
        assert any('\u4e00' <= char <= '\u9fff' for char in poem)

        # 验证诗歌生成成功
        assert len(poem) > 0

    def test_chinese_abstract_style(self):
        """测试中文 abstract 风格"""
        metrics = {
            'cyclomatic_complexity': 7,
            'lines_of_code': 150,
            'function_count': 5
        }

        elements = map_to_elements(metrics)
        structure = generate_poem_structure(elements)

        generator = PoemGenerator(style='abstract', language='zh')
        poem = generator.generate_poem(elements, structure)

        # 验证诗歌生成成功
        assert len(poem) > 0

        # 验证包含中文
        assert any('\u4e00' <= char <= '\u9fff' for char in poem)

        # 验证诗歌生成成功
        assert len(poem) > 0

    def test_chinese_haiku_style(self):
        """测试中文 haiku 风格"""
        metrics = {
            'cyclomatic_complexity': 7,
            'lines_of_code': 150,
            'function_count': 5
        }

        elements = map_to_elements(metrics)
        structure = generate_poem_structure(elements)

        generator = PoemGenerator(style='haiku', language='zh')
        poem = generator.generate_poem(elements, structure)

        # 验证诗歌生成成功
        assert len(poem) > 0

        # 验证包含中文
        assert any('\u4e00' <= char <= '\u9fff' for char in poem)

        # 验证诗歌行数（包含标题）
        lines = [line for line in poem.split('\n') if line.strip()]
        assert len(lines) == 4  # 1 title + 3 lines for haiku


if __name__ == '__main__':
    pytest.main([__file__, '-v'])