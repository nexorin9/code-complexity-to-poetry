"""
可视化模块单元测试
"""

import unittest
import tempfile
import os
import shutil
from src.visualizer import plot_complexity, plot_poem_comparison, plot_complexity_distribution


class TestVisualizer(unittest.TestCase):
    """测试可视化模块"""

    def setUp(self):
        """创建临时测试数据"""
        self.temp_dir = tempfile.mkdtemp()
        self.metrics_list = [
            {
                'filename': 'simple.py',
                'metrics': {
                    'cyclomatic_complexity': 3,
                    'lines_of_code': 35,
                    'function_count': 3
                }
            },
            {
                'filename': 'complex.py',
                'metrics': {
                    'cyclomatic_complexity': 8,
                    'lines_of_code': 85,
                    'function_count': 4
                }
            },
            {
                'filename': 'very_complex.py',
                'metrics': {
                    'cyclomatic_complexity': 15,
                    'lines_of_code': 210,
                    'function_count': 6
                }
            }
        ]

    def tearDown(self):
        """清理临时文件"""
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_plot_complexity(self):
        """测试复杂度图表生成"""
        output_file = os.path.join(self.temp_dir, "test_complexity.png")

        try:
            plot_complexity(self.metrics_list, output_file)
            self.assertTrue(os.path.exists(output_file))
            self.assertGreater(os.path.getsize(output_file), 0)
        except Exception as e:
            self.fail(f"图表生成失败: {e}")

    def test_plot_complexity_empty_list(self):
        """测试空列表处理"""
        output_file = os.path.join(self.temp_dir, "test_empty.png")

        try:
            plot_complexity([], output_file)
            # 应该不会抛出错误，只是打印信息
        except Exception as e:
            self.fail(f"空列表处理失败: {e}")

    def test_plot_complexity_distribution(self):
        """测试复杂度分布图表生成"""
        output_file = os.path.join(self.temp_dir, "test_distribution.png")

        try:
            plot_complexity_distribution(self.metrics_list, output_file)
            self.assertTrue(os.path.exists(output_file))
            self.assertGreater(os.path.getsize(output_file), 0)
        except Exception as e:
            self.fail(f"分布图表生成失败: {e}")

    def test_plot_poem_comparison(self):
        """测试诗歌对比图表生成"""
        output_file = os.path.join(self.temp_dir, "test_poem_comparison.png")
        poems = [
            "Line 1\nLine 2\nLine 3\nLine 4",
            "Line 1\nLine 2\nLine 3\nLine 4\nLine 5\nLine 6",
            "Line 1\nLine 2\nLine 3\nLine 4\nLine 5\nLine 6\nLine 7\nLine 8"
        ]

        try:
            plot_poem_comparison(poems, self.metrics_list, output_file)
            self.assertTrue(os.path.exists(output_file))
            self.assertGreater(os.path.getsize(output_file), 0)
        except Exception as e:
            self.fail(f"诗歌对比图表生成失败: {e}")

    def test_plot_poem_comparison_empty(self):
        """测试诗歌对比空列表处理"""
        output_file = os.path.join(self.temp_dir, "test_poem_empty.png")

        try:
            plot_poem_comparison([], [], output_file)
            # 应该不会抛出错误，只是打印信息
        except Exception as e:
            self.fail(f"诗歌对比空列表处理失败: {e}")


if __name__ == '__main__':
    unittest.main()