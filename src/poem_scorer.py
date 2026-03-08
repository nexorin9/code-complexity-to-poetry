"""
诗歌评分模块
评估诗歌的优美程度
"""

import re
from typing import Dict, Tuple


class PoemScorer:
    """诗歌评分器类"""

    def __init__(self):
        """初始化诗歌评分器"""
        self.scoring_rules = {
            'imagery': {
                'keywords': ['path', 'road', 'stream', 'verse', 'note', 'thread', 'path', 'beam', 'verse', 'note'],
                'weight': 0.25
            },
            'rhythm': {
                'keywords': ['simple', 'complex', 'nested', 'layered'],
                'weight': 0.25
            },
            'structure': {
                'keywords': ['lines', 'stanzas', 'elements', 'complexity'],
                'weight': 0.25
            },
            'coherence': {
                'keywords': ['clear', 'clean', 'straightforward', 'elegant', 'simple', 'complex'],
                'weight': 0.25
            }
        }

    def score_poem(self, poem: str, elements: Dict) -> float:
        """
        根据诗歌元素评分

        Args:
            poem: 诗歌内容
            elements: 诗歌元素字典

        Returns:
            float: 诗歌评分 (0-100)
        """
        scores = {}

        # 意象丰富度评分
        scores['imagery'] = self._score_imagery(poem, elements)

        # 韵律评分
        scores['rhythm'] = self._score_rhythm(poem, elements)

        # 结构合理性评分
        scores['structure'] = self._score_structure(poem, elements)

        # 语义连贯性评分
        scores['coherence'] = self._score_coherence(poem, elements)

        # 计算加权总分
        total_score = sum(scores[key] * self.scoring_rules[key]['weight'] for key in scores)

        return round(total_score, 2)

    def _score_imagery(self, poem: str, elements: Dict) -> float:
        """
        评分：意象丰富度

        Args:
            poem: 诗歌内容
            elements: 诗歌元素字典

        Returns:
            float: 意象评分 (0-100)
        """
        score = 0.0

        # 检查隐喻
        metaphors = elements.get('cyclomatic', {}).get('metaphors', [])
        if metaphors:
            score += 30

        # 检查形容词
        adjectives = elements.get('cyclomatic', {}).get('adjectives', [])
        if len(adjectives) >= 2:
            score += 20

        # 检查诗歌行数
        lines = poem.strip().split('\n')
        if len(lines) >= 4:
            score += 20

        # 检查诗歌深度
        if len(poem) > 50:
            score += 30

        return min(score, 100)

    def _score_rhythm(self, poem: str, elements: Dict) -> float:
        """
        评分：韵律

        Args:
            poem: 诗歌内容
            elements: 诗歌元素字典

        Returns:
            float: 韵律评分 (0-100)
        """
        score = 0.0

        # 检查关键词
        keywords = self.scoring_rules['rhythm']['keywords']
        for keyword in keywords:
            if keyword in poem.lower():
                score += 25

        # 检查复杂度等级
        complexity_level = elements.get('cyclomatic', {}).get('level', 'simple')
        if complexity_level == 'simple':
            score += 35
        elif complexity_level == 'complex':
            score += 25
        elif complexity_level == 'very_complex':
            score += 15
        elif complexity_level == 'extremely_complex':
            score += 10

        return min(score, 100)

    def _score_structure(self, poem: str, elements: Dict) -> float:
        """
        评分：结构合理性

        Args:
            poem: 诗歌内容
            elements: 诗歌元素字典

        Returns:
            float: 结构评分 (0-100)
        """
        score = 0.0

        # 检查分节
        stanzas = poem.strip().split('\n\n')
        if len(stanzas) >= 1:
            score += 25

        # 检查行数
        lines = poem.strip().split('\n')
        if len(lines) >= 4:
            score += 25

        # 检查结构元素
        if 'lines' in poem or 'stanzas' in poem:
            score += 25

        # 检查复杂性
        complexity_level = elements.get('cyclomatic', {}).get('level', 'simple')
        if complexity_level == 'simple':
            score += 25
        elif complexity_level == 'complex':
            score += 20
        elif complexity_level == 'very_complex':
            score += 15
        elif complexity_level == 'extremely_complex':
            score += 15

        return min(score, 100)

    def _score_coherence(self, poem: str, elements: Dict) -> float:
        """
        评分：语义连贯性

        Args:
            poem: 诗歌内容
            elements: 诗歌元素字典

        Returns:
            float: 连贯性评分 (0-100)
        """
        score = 0.0

        # 检查关键词
        keywords = self.scoring_rules['coherence']['keywords']
        for keyword in keywords:
            if keyword in poem.lower():
                score += 25

        # 检查形容词数量
        adjectives = elements.get('cyclomatic', {}).get('adjectives', [])
        if len(adjectives) >= 2:
            score += 25

        # 检查诗歌行数
        lines = poem.strip().split('\n')
        if len(lines) >= 4:
            score += 25

        # 检查诗歌长度
        if len(poem) > 30:
            score += 25

        return min(score, 100)

    def get_poem_recommendation(self, metrics: Dict) -> str:
        """
        根据复杂度推荐诗歌风格

        Args:
            metrics: 复杂度指标字典

        Returns:
            str: 推荐的诗歌风格
        """
        cc_level = metrics.get('cyclomatic_complexity', 1)

        if cc_level <= 5:
            return "simple"
        elif cc_level <= 10:
            return "tech"
        elif cc_level <= 20:
            return "romantic"
        else:
            return "abstract"


def score_poem(poem: str, elements: Dict) -> float:
    """
    评分诗歌的函数式接口

    Args:
        poem: 诗歌内容
        elements: 诗歌元素字典

    Returns:
        float: 诗歌评分 (0-100)
    """
    scorer = PoemScorer()
    return scorer.score_poem(poem, elements)


def get_poem_recommendation(metrics: Dict) -> str:
    """
    获取诗歌风格推荐的函数式接口

    Args:
        metrics: 复杂度指标字典

    Returns:
        str: 推荐的诗歌风格
    """
    scorer = PoemScorer()
    return scorer.get_poem_recommendation(metrics)


if __name__ == "__main__":
    # 测试诗歌评分器
    test_poem = """
Simple path
The short verse
With few threads
Simple elements
    """

    test_metrics = {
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

    score = score_poem(test_poem, elements)
    print(f"诗歌评分: {score}/100")

    recommendation = get_poem_recommendation(test_metrics)
    print(f"推荐诗歌风格: {recommendation}")