"""
代码片段提取模块
从 Python 代码中提取关键代码片段
"""

import ast
import re
import os
from typing import List, Dict, Optional
from pathlib import Path


class CodeFragmentExtractor:
    """代码片段提取器"""

    def __init__(self, filepath: str):
        """
        初始化代码片段提取器

        Args:
            filepath: Python 文件路径
        """
        self.filepath = filepath
        self.tree = None
        self.code_lines = []

    def extract(self) -> Dict:
        """
        提取代码片段

        Returns:
            dict: 包含各种代码片段的字典
        """
        # 读取文件
        self._read_file()

        # 解析 Python 代码
        self._parse_code()

        # 提取各种片段
        fragments = {
            'functions': self._extract_functions(),
            'classes': self._extract_classes(),
            'complex_functions': self._extract_complex_functions(),
            'long_lines': self._extract_long_lines(),
            'imports': self._extract_imports(),
            'comments': self._extract_comments()
        }

        return fragments

    def _read_file(self):
        """读取文件内容"""
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                self.code_lines = f.readlines()
        except FileNotFoundError:
            raise FileNotFoundError(f"文件不存在: {self.filepath}")
        except Exception as e:
            raise Exception(f"读取文件失败: {e}")

    def _parse_code(self):
        """解析 Python 代码"""
        try:
            self.tree = ast.parse(''.join(self.code_lines))
        except SyntaxError as e:
            raise SyntaxError(f"Python 语法错误: {e}")

    def _extract_functions(self) -> List[Dict]:
        """
        提取所有函数定义

        Returns:
            list: 函数信息列表
        """
        functions = []

        for node in ast.walk(self.tree):
            if isinstance(node, ast.FunctionDef):
                func_info = {
                    'name': node.name,
                    'line_number': node.lineno,
                    'end_line_number': node.end_lineno,
                    'arguments': self._get_arguments(node.args),
                    'docstring': ast.get_docstring(node),
                    'complexity': 0  # 可以后续计算
                }
                functions.append(func_info)

        return functions

    def _extract_classes(self) -> List[Dict]:
        """
        提取所有类定义

        Returns:
            list: 类信息列表
        """
        classes = []

        for node in ast.walk(self.tree):
            if isinstance(node, ast.ClassDef):
                class_info = {
                    'name': node.name,
                    'line_number': node.lineno,
                    'end_line_number': node.end_lineno,
                    'methods': [child.name for child in node.body if isinstance(child, ast.FunctionDef)],
                    'docstring': ast.get_docstring(node)
                }
                classes.append(class_info)

        return classes

    def _extract_complex_functions(self, threshold: int = 5) -> List[Dict]:
        """
        提取复杂函数（圈复杂度 >= threshold）

        Args:
            threshold: 圈复杂度阈值

        Returns:
            list: 复杂函数信息列表
        """
        # 使用 radon 计算复杂度
        try:
            from radon.complexity import cc_visit
            cc_results = cc_visit(self.filepath)

            complex_functions = []
            for cc in cc_results:
                if cc.complexity >= threshold:
                    func_info = {
                        'name': cc.name,
                        'complexity': cc.complexity,
                        'lineno': cc.lineno,
                        'end_lineno': cc.end_lineno,
                        'is_method': cc.name.startswith('__') or cc.name.startswith('_')
                    }
                    complex_functions.append(func_info)

            return complex_functions
        except ImportError:
            # 如果 radon 不可用，返回空列表
            return []
        except Exception as e:
            print(f"警告: 无法计算圈复杂度 - {e}")
            return []

    def _extract_long_lines(self, threshold: int = 80) -> List[Dict]:
        """
        提取长行代码

        Args:
            threshold: 行长度阈值（字符数）

        Returns:
            list: 长行代码信息列表
        """
        long_lines = []

        for i, line in enumerate(self.code_lines, 1):
            line = line.rstrip()
            if len(line) > threshold:
                long_lines.append({
                    'line_number': i,
                    'content': line,
                    'length': len(line)
                })

        return long_lines

    def _extract_imports(self) -> List[Dict]:
        """
        提取所有导入语句

        Returns:
            list: 导入信息列表
        """
        imports = []

        for node in ast.walk(self.tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        imports.append({
                            'type': 'import',
                            'module': alias.name,
                            'asname': alias.asname
                        })
                else:
                    module = node.module if node.module else ''
                    for alias in node.names:
                        imports.append({
                            'type': 'from_import',
                            'module': module,
                            'name': alias.name,
                            'asname': alias.asname
                        })

        return imports

    def _extract_comments(self) -> List[Dict]:
        """
        提取代码注释

        Returns:
            list: 注释信息列表
        """
        comments = []

        for i, line in enumerate(self.code_lines, 1):
            stripped = line.strip()
            if stripped.startswith('#'):
                comments.append({
                    'line_number': i,
                    'content': stripped[1:].strip()
                })

        return comments

    def _get_arguments(self, args: ast.arguments) -> List[str]:
        """
        获取函数参数列表

        Args:
            args: 函数参数节点

        Returns:
            list: 参数列表
        """
        arguments = []

        # 位置参数
        for arg in args.args:
            arguments.append(arg.arg)

        # 可变参数
        if args.vararg:
            arguments.append(f"*{args.vararg.arg}")

        # 关键字参数
        for arg in args.kwonlyargs:
            arguments.append(arg.arg)

        if args.kwarg:
            arguments.append(f"**{args.kwarg.arg}")

        return arguments


def extract_code_fragments(filepath: str) -> Dict:
    """
    提取代码片段（函数接口）

    Args:
        filepath: Python 文件路径

    Returns:
        dict: 包含代码片段的字典
    """
    extractor = CodeFragmentExtractor(filepath)
    return extractor.extract()


if __name__ == "__main__":
    # 测试代码片段提取
    test_file = "data/examples/simple.py"

    if not os.path.exists(test_file):
        print(f"测试文件不存在: {test_file}")
    else:
        try:
            fragments = extract_code_fragments(test_file)

            print("代码片段提取结果:")
            print(f"函数数量: {len(fragments['functions'])}")
            print(f"类数量: {len(fragments['classes'])}")
            print(f"复杂函数数量: {len(fragments['complex_functions'])}")
            print(f"长行代码数量: {len(fragments['long_lines'])}")
            print(f"导入语句数量: {len(fragments['imports'])}")
            print(f"注释数量: {len(fragments['comments'])}")

            if fragments['functions']:
                print("\n函数列表:")
                for func in fragments['functions'][:5]:
                    print(f"  {func['name']} (行 {func['line_number']})")

            if fragments['classes']:
                print("\n类列表:")
                for cls in fragments['classes']:
                    print(f"  {cls['name']} (行 {cls['line_number']})")

            if fragments['complex_functions']:
                print("\n复杂函数:")
                for func in fragments['complex_functions']:
                    print(f"  {func['name']} (复杂度: {func['complexity']}, 行 {func['lineno']})")

        except Exception as e:
            print(f"提取失败: {e}")