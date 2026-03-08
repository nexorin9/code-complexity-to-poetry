"""
多语言支持测试
测试中文和英文诗歌生成功能
"""

import pytest
import sys
import os
from pathlib import Path

# 添加 src 目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from poem_generator import PoemGenerator, compose_chinese_poem
from complexity_to_poetry import map_to_elements, generate_poem_structure


class TestMultiLanguage:
    """测试多语言支持"""

    def test_compose_chinese_poem_simple(self):
        """测试生成简单中文诗歌"""
        elements = {
            'cyclomatic': {
                'level': 'simple',
                'adjectives': ['简单', '清晰', '优雅'],
                'metaphors': ['道路', '河流'],
                'numbers': ['1', '2']
            },
            'lines': {
                'level': 'short',
                'adjectives': ['简短', '精炼', '紧凑'],
                'metaphors': ['短诗', '笔记'],
                'numbers': []
            },
            'functions': {
                'level': 'few',
                'adjectives': ['少量', '专注', '最少'],
                'metaphors': ['线程', '路径'],
                'numbers': []
            }
        }

        structure = {
            'lines': 4,
            'stanzas': 1,
            'line_length': 15
        }

        poem = compose_chinese_poem(elements, structure)

        # 验证诗歌行数
        assert len(poem) == 4

        # 验证第一行包含形容词和隐喻
        assert len(poem[0]) > 0
        # 检查是否包含简单级别的中文形容词
        simple_adjectives = ['简单', '清晰', '简洁', '优雅']
        assert any(word in poem[0] for word in simple_adjectives)

        # 验证第二行包含"这"和形容词
        assert '这' in poem[1]
        # 检查是否包含简短级别的中文形容词
        short_adjectives = ['简短', '精炼', '简洁', '紧凑']
        assert any(word in poem[1] for word in short_adjectives)

        # 验证第三行包含"带有"和形容词
        assert '带有' in poem[2]
        # 检查是否包含少量级别的中文形容词
        few_adjectives = ['少量', '最少', '简单', '专注']
        assert any(word in poem[2] for word in few_adjectives)

        # 验证第四行包含数字和形容词
        assert any(str(num) in poem[3] for num in ['1', '2', '3', '4', '5'])
        assert '元素' in poem[3]

    def test_compose_chinese_poem_complex(self):
        """测试生成复杂中文诗歌"""
        elements = {
            'cyclomatic': {
                'level': 'complex',
                'adjectives': ['复杂', '精巧'],
                'metaphors': ['迷宫', '编织图案'],
                'numbers': ['6', '7']
            },
            'lines': {
                'level': 'medium',
                'adjectives': ['中等长度', '适中'],
                'metaphors': ['歌曲', '故事'],
                'numbers': []
            },
            'functions': {
                'level': 'medium',
                'adjectives': ['适度数量', '几个'],
                'metaphors': ['管弦乐队', '合奏'],
                'numbers': []
            }
        }

        structure = {
            'lines': 6,
            'stanzas': 1,
            'line_length': 18
        }

        poem = compose_chinese_poem(elements, structure)

        # 验证诗歌行数
        assert len(poem) == 6

        # 验证所有行都是中文
        for line in poem:
            assert len(line) > 0
            assert any('\u4e00' <= char <= '\u9fff' for char in line)

    def test_poem_generator_with_chinese(self):
        """测试中文诗歌生成器"""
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
        assert 'Code Complexity' in poem

        # 验证包含中文内容
        assert any('\u4e00' <= char <= '\u9fff' for char in poem)

    def test_poem_generator_with_english(self):
        """测试英文诗歌生成器"""
        metrics = {
            'cyclomatic_complexity': 7,
            'lines_of_code': 150,
            'function_count': 5
        }

        elements = map_to_elements(metrics)
        structure = generate_poem_structure(elements)

        generator = PoemGenerator(style='tech', language='en')
        poem = generator.generate_poem(elements, structure)

        # 验证诗歌生成成功
        assert len(poem) > 0
        assert 'Code Complexity' in poem

        # 验证不包含中文
        assert not any('\u4e00' <= char <= '\u9fff' for char in poem)

    def test_poem_generator_default_language(self):
        """测试默认语言（英文）"""
        metrics = {
            'cyclomatic_complexity': 3,
            'lines_of_code': 29,
            'function_count': 3
        }

        elements = map_to_elements(metrics)
        structure = generate_poem_structure(elements)

        generator = PoemGenerator(style='tech')
        poem = generator.generate_poem(elements, structure)

        # 验证默认使用英文
        assert len(poem) > 0
        assert 'Code Simplicity' in poem

    def test_chinese_template_loading(self):
        """测试中文模板加载"""
        generator = PoemGenerator(style='tech', language='zh')

        # 验证模板加载
        assert len(generator.templates) > 0
        assert 'tech' in generator.templates

        # 验证模板内容
        template = generator.templates['tech']
        assert '{line1}' in template
        assert '{line2}' in template
        assert '{line3}' in template
        assert '{line4}' in template
        assert '{title}' in template

    def test_poem_structure_adapts_to_complexity(self):
        """测试中文诗歌结构随复杂度调整"""
        simple_metrics = {
            'cyclomatic_complexity': 3,
            'lines_of_code': 29,
            'function_count': 3
        }

        very_complex_metrics = {
            'cyclomatic_complexity': 15,
            'lines_of_code': 500,
            'function_count': 20
        }

        simple_elements = map_to_elements(simple_metrics)
        simple_structure = generate_poem_structure(simple_elements)

        very_complex_elements = map_to_elements(very_complex_metrics)
        very_complex_structure = generate_poem_structure(very_complex_elements)

        generator = PoemGenerator(style='tech', language='zh')

        simple_poem = generator.generate_poem(simple_elements, simple_structure)
        very_complex_poem = generator.generate_poem(very_complex_elements, very_complex_structure)

        # 验证简单复杂度生成较少行
        simple_lines = [line for line in simple_poem.split('\n') if line.strip()]
        # 复杂复杂度生成较多行
        very_complex_lines = [line for line in very_complex_poem.split('\n') if line.strip()]

        # 简单代码应该生成 4-6 行（包含标题）
        assert 4 <= len(simple_lines) <= 6

        # 复杂代码应该生成更多行（5-8行，包含标题）
        assert len(very_complex_lines) >= 5

    def test_multiple_chinese_poems(self):
        """测试生成多首中文诗歌"""
        metrics = {
            'cyclomatic_complexity': 7,
            'lines_of_code': 150,
            'function_count': 5
        }

        generator = PoemGenerator(style='tech', language='zh')
        poems = generator.generate_multiple_poems([metrics], count=3)

        # 验证生成了 3 首诗歌
        assert len(poems) == 3

        # 验证每首诗歌都包含中文
        for poem in poems:
            assert any('\u4e00' <= char <= '\u9fff' for char in poem)

    def test_chinese_poem_title(self):
        """测试中文诗歌标题生成"""
        metrics = {
            'cyclomatic_complexity': 7,
            'lines_of_code': 150,
            'function_count': 5
        }

        elements = map_to_elements(metrics)
        structure = generate_poem_structure(elements)

        generator = PoemGenerator(style='tech', language='zh')
        poem = generator.generate_poem(elements, structure)

        # 验证标题存在
        assert 'Code Complexity' in poem or 'Code Simplicity' in poem

    def test_chinese_poem_with_different_styles(self):
        """测试不同风格下的中文诗歌生成"""
        metrics = {
            'cyclomatic_complexity': 7,
            'lines_of_code': 150,
            'function_count': 5
        }

        elements = map_to_elements(metrics)
        structure = generate_poem_structure(elements)

        styles = ['tech', 'romantic', 'abstract', 'haiku']

        for style in styles:
            generator = PoemGenerator(style=style, language='zh')
            poem = generator.generate_poem(elements, structure)

            # 验证诗歌生成成功
            assert len(poem) > 0

            # 验证标题包含相关关键词
            assert any(keyword in poem for keyword in ['Complexity', 'Complex', 'Simplicity', 'Simple'])


if __name__ == '__main__':
    pytest.main([__file__, '-v'])