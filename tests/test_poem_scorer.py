"""
诗歌评分模块单元测试
"""

import unittest
from src.poem_scorer import PoemScorer, score_poem, get_poem_recommendation


class TestPoemScorer(unittest.TestCase):
    """测试诗歌评分器"""

    def setUp(self):
        """初始化测试数据"""
        self.scorer = PoemScorer()

    def test_score_poem_simple(self):
        """测试简单诗歌评分"""
        poem = """
Simple path
The short verse
With few threads
Simple elements
"""

        elements = {
            'cyclomatic': {
                'level': 'simple',
                'metaphors': ['path', 'road'],
                'adjectives': ['simple', 'clean']
            }
        }

        score = self.scorer.score_poem(poem, elements)

        self.assertIsInstance(score, float)
        self.assertGreater(score, 0)
        self.assertLessEqual(score, 100)

    def test_score_poem_complex(self):
        """测试复杂诗歌评分"""
        poem = """
Complex path
The complex verse
With many threads
Complex elements
Deep nested depths
Weaving patterns
Nested depths
"""

        elements = {
            'cyclomatic': {
                'level': 'complex',
                'metaphors': ['labyrinth', 'weaving patterns'],
                'adjectives': ['complex', 'intricate']
            }
        }

        score = self.scorer.score_poem(poem, elements)

        self.assertIsInstance(score, float)
        self.assertGreater(score, 0)
        self.assertLessEqual(score, 100)

    def test_score_poem_very_complex(self):
        """测试非常复杂诗歌评分"""
        poem = """
Very complex path
The very complex verse
With many threads
Very complex elements
Deep nested depths
Weaving patterns
Nested depths
Complex maze
Forest of connections
Architectural wonder
"""

        elements = {
            'cyclomatic': {
                'level': 'very_complex',
                'metaphors': ['maze', 'forest', 'web of connections'],
                'adjectives': ['very complex', 'deeply nested', 'intricate']
            }
        }

        score = self.scorer.score_poem(poem, elements)

        self.assertIsInstance(score, float)
        self.assertGreater(score, 0)
        self.assertLessEqual(score, 100)

    def test_score_poem_empty(self):
        """测试空诗歌评分"""
        poem = ""
        elements = {}

        score = self.scorer.score_poem(poem, elements)

        self.assertIsInstance(score, float)
        self.assertGreaterEqual(score, 0)

    def test_get_poem_recommendation_simple(self):
        """测试简单复杂度推荐"""
        metrics = {
            'cyclomatic_complexity': 3,
            'lines_of_code': 35,
            'function_count': 3
        }

        recommendation = self.scorer.get_poem_recommendation(metrics)

        self.assertIn(recommendation, ['simple', 'tech', 'romantic', 'abstract'])
        self.assertEqual(recommendation, 'simple')

    def test_get_poem_recommendation_complex(self):
        """测试中等复杂度推荐"""
        metrics = {
            'cyclomatic_complexity': 8,
            'lines_of_code': 85,
            'function_count': 4
        }

        recommendation = self.scorer.get_poem_recommendation(metrics)

        self.assertIn(recommendation, ['simple', 'tech', 'romantic', 'abstract'])
        self.assertEqual(recommendation, 'tech')

    def test_get_poem_recommendation_very_complex(self):
        """测试高复杂度推荐"""
        metrics = {
            'cyclomatic_complexity': 15,
            'lines_of_code': 210,
            'function_count': 6
        }

        recommendation = self.scorer.get_poem_recommendation(metrics)

        self.assertIn(recommendation, ['simple', 'tech', 'romantic', 'abstract'])
        self.assertEqual(recommendation, 'romantic')

    def test_get_poem_recommendation_extremely_complex(self):
        """测试极高复杂度推荐"""
        metrics = {
            'cyclomatic_complexity': 25,
            'lines_of_code': 500,
            'function_count': 10
        }

        recommendation = self.scorer.get_poem_recommendation(metrics)

        self.assertIn(recommendation, ['simple', 'tech', 'romantic', 'abstract'])
        self.assertEqual(recommendation, 'abstract')

    def test_score_poem_functional_interface(self):
        """测试函数式接口"""
        poem = """
Simple path
The short verse
With few threads
Simple elements
"""

        metrics = {
            'cyclomatic_complexity': 3,
            'lines_of_code': 35,
            'function_count': 3
        }

        elements = {
            'cyclomatic': {
                'level': 'simple',
                'metaphors': ['path', 'road'],
                'adjectives': ['simple', 'clean']
            }
        }

        score = score_poem(poem, elements)
        self.assertIsInstance(score, float)

        recommendation = get_poem_recommendation(metrics)
        self.assertIn(recommendation, ['simple', 'tech', 'romantic', 'abstract'])


if __name__ == '__main__':
    unittest.main()