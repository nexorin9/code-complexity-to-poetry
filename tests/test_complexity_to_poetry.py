"""
复杂度到诗歌元素转换单元测试
"""

import unittest
import tempfile
import os
from src.complexity_to_poetry import map_to_elements, generate_poem_structure, compose_poem_text


class TestComplexityToPoetry(unittest.TestCase):
    """测试复杂度到诗歌元素转换"""

    def test_map_to_elements_simple(self):
        """测试简单复杂度映射"""
        metrics = {
            'cyclomatic_complexity': 3,
            'lines_of_code': 20,
            'function_count': 2
        }

        elements = map_to_elements(metrics)

        self.assertIn('cyclomatic', elements)
        self.assertIn('lines', elements)
        self.assertIn('functions', elements)
        self.assertEqual(elements['cyclomatic']['level'], 'simple')
        self.assertEqual(elements['lines']['level'], 'short')
        self.assertEqual(elements['functions']['level'], 'few')

    def test_map_to_elements_complex(self):
        """测试复杂复杂度映射"""
        metrics = {
            'cyclomatic_complexity': 8,
            'lines_of_code': 150,
            'function_count': 7
        }

        elements = map_to_elements(metrics)

        self.assertIn('cyclomatic', elements)
        self.assertIn('lines', elements)
        self.assertIn('functions', elements)
        self.assertEqual(elements['cyclomatic']['level'], 'complex')
        self.assertEqual(elements['lines']['level'], 'medium')
        self.assertEqual(elements['functions']['level'], 'medium')

    def test_map_to_elements_very_complex(self):
        """测试非常复杂映射"""
        metrics = {
            'cyclomatic_complexity': 15,
            'lines_of_code': 300,
            'function_count': 20
        }

        elements = map_to_elements(metrics)

        self.assertIn('cyclomatic', elements)
        self.assertIn('lines', elements)
        self.assertIn('functions', elements)
        self.assertEqual(elements['cyclomatic']['level'], 'very_complex')
        self.assertEqual(elements['lines']['level'], 'long')
        self.assertEqual(elements['functions']['level'], 'many')

    def test_generate_poem_structure_simple(self):
        """测试简单诗歌结构生成"""
        elements = {
            'cyclomatic': {'level': 'simple'},
            'lines': {'level': 'short'},
            'functions': {'level': 'few'}
        }

        structure = generate_poem_structure(elements)

        self.assertEqual(structure['lines'], 4)
        self.assertEqual(structure['stanzas'], 1)
        self.assertEqual(structure['line_length'], 15)

    def test_generate_poem_structure_very_complex(self):
        """测试非常复杂诗歌结构生成"""
        elements = {
            'cyclomatic': {'level': 'extremely_complex'},
            'lines': {'level': 'very_long'},
            'functions': {'level': 'very_many'}
        }

        structure = generate_poem_structure(elements)

        self.assertEqual(structure['lines'], 12)
        self.assertEqual(structure['stanzas'], 2)
        self.assertEqual(structure['line_length'], 25)

    def test_compose_poem_text(self):
        """测试诗歌文本组合"""
        elements = {
            'cyclomatic': {
                'level': 'simple',
                'metaphors': ['path', 'road'],
                'adjectives': ['simple', 'clean']
            },
            'lines': {
                'level': 'short',
                'metaphors': ['verse', 'note'],
                'adjectives': ['short', 'brief']
            },
            'functions': {
                'level': 'few',
                'metaphors': ['thread', 'path'],
                'adjectives': ['few', 'minimal']
            }
        }

        structure = {
            'lines': 4,
            'stanzas': 1,
            'line_length': 15
        }

        poem = compose_poem_text(elements, structure)

        self.assertIsInstance(poem, list)
        self.assertEqual(len(poem), 4)
        self.assertTrue(all(isinstance(line, str) for line in poem))

    def test_empty_metrics(self):
        """测试空指标处理"""
        elements = map_to_elements({})

        self.assertIn('cyclomatic', elements)
        self.assertIn('lines', elements)
        self.assertIn('functions', elements)


if __name__ == '__main__':
    unittest.main()