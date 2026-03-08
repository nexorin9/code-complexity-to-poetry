"""
代码片段测试
测试代码片段提取和代码诗歌生成功能
"""

import pytest
import sys
import os
from pathlib import Path

# 添加 src 目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from code_fragment_extractor import CodeFragmentExtractor, extract_code_fragments
from code_poem_generator import CodePoemGenerator, generate_code_poem


class TestCodeFragmentExtractor:
    """测试代码片段提取器"""

    def test_extract_simple_file(self):
        """测试提取简单文件"""
        test_file = "data/examples/simple.py"

        if not os.path.exists(test_file):
            pytest.skip(f"测试文件不存在: {test_file}")

        fragments = extract_code_fragments(test_file)

        # 验证提取结果
        assert 'functions' in fragments
        assert 'classes' in fragments
        assert 'complex_functions' in fragments
        assert 'long_lines' in fragments
        assert 'imports' in fragments
        assert 'comments' in fragments

    def test_extract_complex_file(self):
        """测试提取复杂文件"""
        test_file = "data/examples/very_complex.py"

        if not os.path.exists(test_file):
            pytest.skip(f"测试文件不存在: {test_file}")

        fragments = extract_code_fragments(test_file)

        # 验证提取结果
        assert 'functions' in fragments
        assert 'classes' in fragments
        assert 'complex_functions' in fragments

        # 验证复杂函数被提取
        if fragments['complex_functions']:
            for func in fragments['complex_functions']:
                assert 'name' in func
                assert 'complexity' in func
                assert func['complexity'] >= 5

    def test_extract_nonexistent_file(self):
        """测试提取不存在的文件"""
        with pytest.raises(FileNotFoundError):
            extract_code_fragments("nonexistent.py")

    def test_extract_invalid_python_file(self):
        """测试提取无效的 Python 文件"""
        test_file = "../data/examples/complex.py"

        if not os.path.exists(test_file):
            pytest.skip(f"测试文件不存在: {test_file}")

        # 这个文件应该能正常解析
        fragments = extract_code_fragments(test_file)
        assert 'functions' in fragments


class TestCodePoemGenerator:
    """测试代码诗歌生成器"""

    def test_generate_code_poem(self):
        """测试生成代码诗歌"""
        test_file = "data/examples/simple.py"

        if not os.path.exists(test_file):
            pytest.skip(f"测试文件不存在: {test_file}")

        generator = CodePoemGenerator(style='tech', language='en')
        elements = {
            'cyclomatic': {'level': 'simple', 'adjectives': ['simple'], 'metaphors': ['path'], 'numbers': ['1']},
            'lines': {'level': 'short', 'adjectives': ['compact'], 'metaphors': ['glance'], 'numbers': []},
            'functions': {'level': 'few', 'adjectives': ['few'], 'metaphors': ['threads'], 'numbers': []}
        }
        structure = {'lines': 12, 'stanzas': 3, 'line_length': 20}

        poem = generator.generate_code_poem(test_file, elements, structure)

        # 验证诗歌生成成功
        assert len(poem) > 0

        # 验证包含代码引用标记
        assert '[代码引用' in poem

    def test_generate_multiple_code_poems(self):
        """测试生成多个代码诗歌"""
        test_file = "data/examples/simple.py"

        if not os.path.exists(test_file):
            pytest.skip(f"测试文件不存在: {test_file}")

        generator = CodePoemGenerator(style='tech', language='en')
        metrics = {
            'cyclomatic_complexity': 3,
            'lines_of_code': 29,
            'function_count': 3
        }
        poems = generator.generate_multiple_code_poems(test_file, [metrics], count=3)

        # 验证生成了 3 首诗歌
        assert len(poems) == 3

        # 验证每首诗都包含代码引用
        for poem in poems:
            assert len(poem) > 0
            assert '[代码引用' in poem

    def test_generate_code_poem_with_complex_functions(self):
        """测试生成包含复杂函数的代码诗歌"""
        test_file = "data/examples/very_complex.py"

        if not os.path.exists(test_file):
            pytest.skip(f"测试文件不存在: {test_file}")

        generator = CodePoemGenerator(style='tech', language='en')
        elements = {
            'cyclomatic': {'level': 'very_complex', 'adjectives': ['complex'], 'metaphors': ['maze'], 'numbers': ['15']},
            'lines': {'level': 'long', 'adjectives': ['long'], 'metaphors': ['story'], 'numbers': []},
            'functions': {'level': 'many', 'adjectives': ['many'], 'metaphors': ['sea'], 'numbers': []}
        }
        structure = {'lines': 12, 'stanzas': 3, 'line_length': 20}

        poem = generator.generate_code_poem(test_file, elements, structure)

        # 验证诗歌生成成功
        assert len(poem) > 0

        # 验证包含代码引用
        assert '[代码引用' in poem


class TestGenerateCodePoem:
    """测试代码诗歌生成函数接口"""

    def test_generate_code_poem_function(self):
        """测试代码诗歌生成函数"""
        test_file = "data/examples/simple.py"

        if not os.path.exists(test_file):
            pytest.skip(f"测试文件不存在: {test_file}")

        poems = generate_code_poem(test_file, style='tech', language='en', count=1)

        # 验证生成了 1 首诗歌
        assert len(poems) == 1

        # 验证诗歌包含代码引用
        assert len(poems[0]) > 0
        assert '[代码引用' in poems[0]

    def test_generate_multiple_code_poems_function(self):
        """测试生成多个代码诗歌函数"""
        test_file = "data/examples/simple.py"

        if not os.path.exists(test_file):
            pytest.skip(f"测试文件不存在: {test_file}")

        metrics = {
            'cyclomatic_complexity': 3,
            'lines_of_code': 29,
            'function_count': 3
        }
        poems = generate_code_poem(test_file, style='tech', language='en', count=5)

        # 验证生成了 5 首诗歌
        assert len(poems) == 5

        # 验证每首诗都包含代码引用
        for poem in poems:
            assert len(poem) > 0
            assert '[代码引用' in poem


if __name__ == '__main__':
    pytest.main([__file__, '-v'])