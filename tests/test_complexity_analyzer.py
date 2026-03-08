"""
复杂度分析工具单元测试
"""

import unittest
import os
import tempfile
from src.complexity_analyzer import analyze_complexity, analyze_directory


class TestComplexityAnalyzer(unittest.TestCase):
    """测试复杂度分析器"""

    def setUp(self):
        """创建临时测试文件"""
        self.temp_dir = tempfile.mkdtemp()
        self.simple_code = """
def add(a, b):
    return a + b
"""
        self.complex_code = """
def calculate(a, b, c):
    result = a + b
    if result > 0:
        result = result * c
    else:
        result = result / c
    return result
"""
        self.very_complex_code = """
def complex_function(a, b, c, d, e, f, g):
    result = a + b
    if result > 0:
        result = result * c
    else:
        result = result / c
    if result > 10:
        result = result - d
    else:
        result = result + d
    if result > 20:
        result = result * e
    else:
        result = result / e
    if result > 30:
        result = result - f
    else:
        result = result + f
    if result > 40:
        result = result * g
    else:
        result = result / g
    return result
"""

    def tearDown(self):
        """清理临时文件"""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_analyze_simple_code(self):
        """测试简单代码分析"""
        simple_file = os.path.join(self.temp_dir, "simple.py")
        with open(simple_file, 'w') as f:
            f.write(self.simple_code)

        metrics = analyze_complexity(simple_file)

        self.assertIn('cyclomatic_complexity', metrics)
        self.assertIn('lines_of_code', metrics)
        self.assertIn('function_count', metrics)
        self.assertGreaterEqual(metrics['lines_of_code'], 3)
        self.assertGreaterEqual(metrics['function_count'], 1)

    def test_analyze_complex_code(self):
        """测试复杂代码分析"""
        complex_file = os.path.join(self.temp_dir, "complex.py")
        with open(complex_file, 'w') as f:
            f.write(self.complex_code)

        metrics = analyze_complexity(complex_file)

        self.assertIn('cyclomatic_complexity', metrics)
        self.assertIn('lines_of_code', metrics)
        self.assertIn('function_count', metrics)
        self.assertGreater(metrics['cyclomatic_complexity'], 1)

    def test_analyze_directory(self):
        """测试目录分析"""
        # 创建多个文件
        files = {
            'simple.py': self.simple_code,
            'complex.py': self.complex_code,
            'very_complex.py': self.very_complex_code
        }

        for filename, code in files.items():
            filepath = os.path.join(self.temp_dir, filename)
            with open(filepath, 'w') as f:
                f.write(code)

        results = analyze_directory(self.temp_dir)

        self.assertIsInstance(results, list)
        self.assertGreater(len(results), 0)

        # 验证结果包含必要字段
        for result in results:
            self.assertIn('filepath', result)
            self.assertIn('metrics', result)
            self.assertIn('cyclomatic_complexity', result['metrics'])
            self.assertIn('lines_of_code', result['metrics'])
            self.assertIn('function_count', result['metrics'])

    def test_nonexistent_file(self):
        """测试不存在的文件"""
        with self.assertRaises(FileNotFoundError):
            analyze_complexity('nonexistent.py')

    def test_non_python_file(self):
        """测试非 Python 文件"""
        non_python_file = os.path.join(self.temp_dir, "test.txt")
        with open(non_python_file, 'w') as f:
            f.write("This is not Python code")

        with self.assertRaises(ValueError):
            analyze_complexity(non_python_file)


if __name__ == '__main__':
    unittest.main()