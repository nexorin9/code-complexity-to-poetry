"""
批量处理模块测试
测试批量分析多个项目，生成综合诗歌功能
"""

import pytest
import sys
import os
from pathlib import Path

# 添加 src 目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from batch_processor import BatchProcessor, analyze_multiple_projects, generate_summary_poem, generate_batch_report
from complexity_analyzer import analyze_complexity


class TestBatchProcessor:
    """测试批量处理器"""

    def test_batch_processor_init(self):
        """测试批量处理器初始化"""
        processor = BatchProcessor(style='tech', language='en')

        assert processor.style == 'tech'
        assert processor.language == 'en'
        assert processor.generator is not None

    def test_analyze_multiple_projects(self):
        """测试批量分析多个项目"""
        test_projects = [
            {'filepath': 'data/examples/simple.py', 'metadata': {'name': 'Simple Project'}},
            {'filepath': 'data/examples/complex.py', 'metadata': {'name': 'Complex Project'}},
            {'filepath': 'data/examples/very_complex.py', 'metadata': {'name': 'Very Complex Project'}}
        ]

        metrics_list, summary_stats = analyze_multiple_projects(test_projects)

        # 验证返回结果
        assert len(metrics_list) > 0
        assert 'total_projects' in summary_stats
        assert 'total_files' in summary_stats
        assert 'total_lines' in summary_stats
        assert 'total_functions' in summary_stats

    def test_analyze_multiple_projects_with_missing_files(self):
        """测试批量分析包含不存在的文件"""
        test_projects = [
            {'filepath': 'data/examples/simple.py', 'metadata': {'name': 'Simple Project'}},
            {'filepath': 'nonexistent.py', 'metadata': {'name': 'Nonexistent Project'}},
            {'filepath': 'data/examples/complex.py', 'metadata': {'name': 'Complex Project'}}
        ]

        metrics_list, summary_stats = analyze_multiple_projects(test_projects)

        # 验证只分析了存在的文件
        assert len(metrics_list) == 2
        assert summary_stats['total_files'] == 2

    def test_analyze_multiple_projects_empty_list(self):
        """测试批量分析空列表"""
        metrics_list, summary_stats = analyze_multiple_projects([])

        # 验证返回空结果
        assert len(metrics_list) == 0
        assert summary_stats['total_projects'] == 0

    def test_generate_summary_poem(self):
        """测试生成综合诗歌"""
        test_projects = [
            {'filepath': 'data/examples/simple.py', 'metadata': {'name': 'Simple Project'}},
            {'filepath': 'data/examples/complex.py', 'metadata': {'name': 'Complex Project'}}
        ]

        metrics_list, _ = analyze_multiple_projects(test_projects)

        poems = generate_summary_poem(metrics_list, count=1)

        # 验证生成了 1 首诗歌
        assert len(poems) == 1

        # 验证诗歌包含项目信息
        assert '[综合分析' in poems[0]

    def test_generate_multiple_summary_poems(self):
        """测试生成多首综合诗歌"""
        test_projects = [
            {'filepath': 'data/examples/simple.py', 'metadata': {'name': 'Simple Project'}}
        ]

        metrics_list, _ = analyze_multiple_projects(test_projects)

        poems = generate_summary_poem(metrics_list, count=3)

        # 验证生成了 3 首诗歌
        assert len(poems) == 3

    def test_generate_summary_poem_empty_list(self):
        """测试空列表生成诗歌"""
        poems = generate_summary_poem([], count=1)

        # 验证返回空列表
        assert poems == []

    def test_generate_batch_report(self):
        """测试生成批量分析报告"""
        test_projects = [
            {'filepath': 'data/examples/simple.py', 'metadata': {'name': 'Simple Project'}},
            {'filepath': 'data/examples/complex.py', 'metadata': {'name': 'Complex Project'}}
        ]

        report = generate_batch_report(test_projects, "test_batch_report.txt", count=1)

        # 验证报告内容
        assert 'output_file' in report
        assert 'summary_stats' in report
        assert 'poems_count' in report

        # 验证报告文件存在
        assert os.path.exists(report['output_file'])

    def test_generate_batch_report_with_missing_files(self):
        """测试生成包含不存在的文件的报告"""
        test_projects = [
            {'filepath': 'data/examples/simple.py', 'metadata': {'name': 'Simple Project'}},
            {'filepath': 'nonexistent.py', 'metadata': {'name': 'Nonexistent Project'}}
        ]

        report = generate_batch_report(test_projects, "test_batch_report.txt", count=1)

        # 验证报告生成成功
        assert os.path.exists(report['output_file'])

    def test_batch_processor_with_chinese(self):
        """测试批量处理器中文支持"""
        processor = BatchProcessor(style='tech', language='zh')

        test_projects = [
            {'filepath': 'data/examples/simple.py', 'metadata': {'name': '简单项目'}}
        ]

        metrics_list, _ = processor.analyze_multiple_projects(test_projects)

        assert len(metrics_list) > 0

        poems = processor.generate_summary_poem(metrics_list, count=1)

        # 验证诗歌生成成功
        assert len(poems) > 0

    def test_batch_processor_with_different_styles(self):
        """测试批量处理器不同风格"""
        styles = ['tech', 'romantic', 'abstract', 'haiku']

        for style in styles:
            processor = BatchProcessor(style=style, language='en')

            test_projects = [
                {'filepath': 'data/examples/simple.py', 'metadata': {'name': 'Simple Project'}}
            ]

            metrics_list, _ = processor.analyze_multiple_projects(test_projects)

            assert len(metrics_list) > 0

            poems = processor.generate_summary_poem(metrics_list, count=1)

            # 验证诗歌生成成功
            assert len(poems) > 0

    def test_summary_stats_calculation(self):
        """测试汇总统计计算"""
        test_projects = [
            {'filepath': 'data/examples/simple.py', 'metadata': {'name': 'Simple Project'}},
            {'filepath': 'data/examples/complex.py', 'metadata': {'name': 'Complex Project'}},
            {'filepath': 'data/examples/very_complex.py', 'metadata': {'name': 'Very Complex Project'}}
        ]

        metrics_list, summary_stats = analyze_multiple_projects(test_projects)

        # 验证统计计算正确
        assert summary_stats['total_projects'] == len(metrics_list)
        assert summary_stats['total_files'] == len(metrics_list)

        expected_lines = sum(m['lines_of_code'] for m in metrics_list)
        assert summary_stats['total_lines'] == expected_lines

        expected_functions = sum(m['function_count'] for m in metrics_list)
        assert summary_stats['total_functions'] == expected_functions

        expected_classes = sum(m.get('class_count', 0) for m in metrics_list)
        assert summary_stats['total_classes'] == expected_classes


if __name__ == '__main__':
    pytest.main([__file__, '-v'])