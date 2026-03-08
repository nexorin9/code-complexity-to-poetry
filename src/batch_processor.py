"""
批量处理模块
支持批量分析多个项目，生成综合诗歌
"""

import os
import sys
import ast
from typing import List, Dict, Tuple
from pathlib import Path

from complexity_analyzer import analyze_complexity
from code_poem_generator import generate_code_poem
from poem_generator import PoemGenerator
from complexity_to_poetry import map_to_elements, generate_poem_structure


class BatchProcessor:
    """批量处理器"""

    def __init__(self, style: str = "tech", language: str = "en"):
        """
        初始化批量处理器

        Args:
            style: 诗歌风格
            language: 语言（en, zh）
        """
        self.style = style
        self.language = language
        self.generator = PoemGenerator(style=style, language=language)

    def analyze_multiple_projects(self, project_list: List[Dict]) -> Tuple[List[Dict], Dict]:
        """
        批量分析多个项目

        Args:
            project_list: 项目列表，每个项目包含 filepath 和可选的 metadata

        Returns:
            tuple: (metrics_list, summary_stats)
        """
        metrics_list = []
        total_files = 0
        total_lines = 0
        total_functions = 0
        total_classes = 0

        print(f"\n开始批量分析 {len(project_list)} 个项目...\n")

        for i, project in enumerate(project_list, 1):
            filepath = project.get('filepath', '')
            metadata = project.get('metadata', {})

            if not os.path.exists(filepath):
                print(f"⚠️  跳过不存在的文件: {filepath}")
                continue

            # 分析项目
            try:
                metrics = analyze_complexity(filepath)
                # 添加类数量（如果分析器没有提供）
                if 'class_count' not in metrics:
                    try:
                        with open(filepath, 'r', encoding='utf-8') as f:
                            code = f.read()
                        tree = ast.parse(code)
                        class_count = sum(1 for node in ast.walk(tree) if isinstance(node, ast.ClassDef))
                        metrics['class_count'] = class_count
                    except:
                        metrics['class_count'] = 0

                metrics['project_name'] = metadata.get('name', os.path.basename(filepath))
                metrics_list.append(metrics)

                # 统计信息
                total_files += 1
                total_lines += metrics.get('lines_of_code', 0)
                total_functions += metrics.get('function_count', 0)
                total_classes += metrics.get('class_count', 0)

                print(f"✓ 项目 {i}/{len(project_list)}: {metrics['project_name']}")
                print(f"  圈复杂度: {metrics['cyclomatic_complexity']}")
                print(f"  代码行数: {metrics['lines_of_code']}")
                print(f"  函数数量: {metrics['function_count']}")
                print()

            except Exception as e:
                print(f"✗ 分析失败: {filepath} - {e}\n")

        # 生成汇总统计
        summary_stats = {
            'total_projects': len(metrics_list),
            'total_files': total_files,
            'total_lines': total_lines,
            'total_functions': total_functions,
            'total_classes': total_classes
        }

        return metrics_list, summary_stats

    def generate_summary_poem(self, metrics_list: List[Dict], count: int = 1) -> List[str]:
        """
        生成综合诗歌（基于多个项目的复杂度）

        Args:
            metrics_list: 复杂度指标列表
            count: 生成数量

        Returns:
            list: 生成的诗歌列表
        """
        if not metrics_list:
            return []

        poems = []

        # 计算平均复杂度
        avg_cyclomatic = sum(m['cyclomatic_complexity'] for m in metrics_list) / len(metrics_list)
        avg_lines = sum(m['lines_of_code'] for m in metrics_list) / len(metrics_list)
        avg_functions = sum(m['function_count'] for m in metrics_list) / len(metrics_list)
        avg_classes = sum(m.get('class_count', 0) for m in metrics_list) / len(metrics_list) if metrics_list else 0

        # 创建综合指标
        combined_metrics = {
            'cyclomatic_complexity': avg_cyclomatic,
            'lines_of_code': avg_lines,
            'function_count': avg_functions,
            'class_count': avg_classes
        }

        # 生成多首诗歌
        for i in range(count):
            elements = map_to_elements(combined_metrics)
            structure = generate_poem_structure(elements)

            # 生成诗歌
            poem = self.generator.generate_poem(elements, structure)

            # 添加项目信息
            project_names = [m['project_name'] for m in metrics_list]
            poem_with_projects = f"\n[综合分析 - {', '.join(project_names[:3])}{'...' if len(project_names) > 3 else ''}]\n{poem}"

            poems.append(poem_with_projects)

        return poems

    def generate_batch_report(
        self,
        project_list: List[Dict],
        output_file: str = "batch_report.txt",
        count: int = 1
    ) -> Dict:
        """
        生成批量分析报告

        Args:
            project_list: 项目列表
            output_file: 输出文件路径
            count: 生成诗歌数量

        Returns:
            dict: 报告统计信息
        """
        # 分析所有项目
        metrics_list, summary_stats = self.analyze_multiple_projects(project_list)

        # 生成综合诗歌
        poems = self.generate_summary_poem(metrics_list, count)

        # 生成报告
        report_lines = []
        report_lines.append("=" * 80)
        report_lines.append("代码复杂度批量分析报告")
        report_lines.append("=" * 80)
        report_lines.append(f"\n分析时间: {summary_stats['total_projects']} 个项目")
        report_lines.append(f"文件总数: {summary_stats['total_files']}")
        report_lines.append(f"代码总行数: {summary_stats['total_lines']}")
        report_lines.append(f"函数总数: {summary_stats['total_functions']}")
        report_lines.append(f"类总数: {summary_stats['total_classes']}")
        report_lines.append("\n" + "-" * 80)

        # 详细分析
        report_lines.append("\n详细分析:")
        report_lines.append("-" * 80)
        for i, metrics in enumerate(metrics_list, 1):
            report_lines.append(f"\n{i}. {metrics['project_name']}")
            report_lines.append(f"   圈复杂度: {metrics['cyclomatic_complexity']}")
            report_lines.append(f"   代码行数: {metrics['lines_of_code']}")
            report_lines.append(f"   函数数量: {metrics['function_count']}")
            report_lines.append(f"   类数量: {metrics.get('class_count', 0)}")

        # 诗歌部分
        report_lines.append("\n" + "-" * 80)
        report_lines.append("\n生成的诗歌:")
        report_lines.append("-" * 80)
        for i, poem in enumerate(poems, 1):
            report_lines.append(f"\n[诗歌 {i}]\n{poem}")

        # 写入文件
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(report_lines))

        print(f"\n✓ 批量分析报告已生成: {output_file}")

        return {
            'output_file': output_file,
            'summary_stats': summary_stats,
            'poems_count': len(poems)
        }


def analyze_multiple_projects(project_list: List[Dict]) -> Tuple[List[Dict], Dict]:
    """
    批量分析多个项目（函数接口）

    Args:
        project_list: 项目列表

    Returns:
        tuple: (metrics_list, summary_stats)
    """
    processor = BatchProcessor()
    return processor.analyze_multiple_projects(project_list)


def generate_summary_poem(metrics_list: List[Dict], count: int = 1) -> List[str]:
    """
    生成综合诗歌（函数接口）

    Args:
        metrics_list: 复杂度指标列表
        count: 生成数量

    Returns:
        list: 生成的诗歌列表
    """
    processor = BatchProcessor()
    return processor.generate_summary_poem(metrics_list, count)


def generate_batch_report(
    project_list: List[Dict],
    output_file: str = "batch_report.txt",
    count: int = 1
) -> Dict:
    """
    生成批量分析报告（函数接口）

    Args:
        project_list: 项目列表
        output_file: 输出文件路径
        count: 生成诗歌数量

    Returns:
        dict: 报告统计信息
    """
    processor = BatchProcessor()
    return processor.generate_batch_report(project_list, output_file, count)


if __name__ == "__main__":
    # 测试批量处理
    test_projects = [
        {'filepath': 'data/examples/simple.py', 'metadata': {'name': 'Simple Project'}},
        {'filepath': 'data/examples/complex.py', 'metadata': {'name': 'Complex Project'}},
        {'filepath': 'data/examples/very_complex.py', 'metadata': {'name': 'Very Complex Project'}}
    ]

    processor = BatchProcessor(style='tech', language='en')

    # 生成批量报告
    report = processor.generate_batch_report(test_projects, "batch_report.txt", count=2)

    print("\n批量处理完成!")
    print(f"输出文件: {report['output_file']}")
    print(f"生成诗歌: {report['poems_count']} 首")