"""
示例报告生成器
生成完整的项目分析报告示例
"""

import sys
from pathlib import Path

# 添加 src 到路径
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from complexity_analyzer import analyze_directory
from complexity_to_poetry import map_to_elements, generate_poem_structure
from poem_generator import PoemGenerator
from poem_scorer import score_poem, get_poem_recommendation
from visualizer import plot_complexity, plot_complexity_distribution


def generate_report(directory='data/examples/', output_file='analysis_report.txt'):
    """
    生成完整的分析报告

    Args:
        directory: 要分析的目录
        output_file: 输出文件路径
    """
    print(f"分析目录: {directory}")
    print("=" * 60)

    # 分析目录
    results = analyze_directory(directory)

    # 生成报告
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("=" * 60 + "\n")
        f.write("代码复杂度分析报告\n")
        f.write(f"生成时间: {Path(output_file).stat().st_mtime}\n")
        f.write("=" * 60 + "\n\n")

        # 统计信息
        f.write("【统计信息】\n")
        f.write(f"分析文件数: {len(results)}\n")
        total_cc = sum(r['metrics']['cyclomatic_complexity'] for r in results)
        total_loc = sum(r['metrics']['lines_of_code'] for r in results)
        total_funcs = sum(r['metrics']['function_count'] for r in results)
        f.write(f"总圈复杂度: {total_cc}\n")
        f.write(f"总代码行数: {total_loc}\n")
        f.write(f"总函数数: {total_funcs}\n\n")

        # 详细分析
        f.write("【详细分析】\n\n")

        for idx, result in enumerate(results, 1):
            filename = result['filename']
            metrics = result['metrics']

            f.write(f"文件 {idx}: {filename}\n")
            f.write("-" * 40 + "\n")
            f.write(f"  圈复杂度: {metrics['cyclomatic_complexity']}\n")
            f.write(f"  代码行数: {metrics['lines_of_code']}\n")
            f.write(f"  函数数量: {metrics['function_count']}\n")

            # 生成诗歌
            elements = map_to_elements(metrics)
            structure = generate_poem_structure(elements)
            generator = PoemGenerator(style='tech')
            poem = generator.generate_poem(elements, structure)

            # 评分
            score = score_poem(poem, elements)
            recommendation = get_poem_recommendation(metrics)

            f.write(f"\n  生成的诗歌 ({recommendation} 风格):\n")
            for line in poem:
                f.write(f"    {line}\n")
            f.write(f"\n  诗歌评分: {score:.2f}/100\n")
            f.write("\n")

        # 推荐风格
        f.write("\n【风格推荐】\n")
        for result in results:
            metrics = result['metrics']
            recommendation = get_poem_recommendation(metrics)
            f.write(f"  {result['filename']}: {recommendation} 风格\n")

        # 生成可视化
        f.write("\n\n【生成可视化图表】\n")
        try:
            plot_complexity(results, 'complexity_report.png')
            f.write("  ✓ 复杂度分布图已生成: complexity_report.png\n")
        except Exception as e:
            f.write(f"  ✗ 图表生成失败: {e}\n")

        try:
            plot_complexity_distribution(results, 'complexity_distribution_report.png')
            f.write("  ✓ 复杂度分布直方图已生成: complexity_distribution_report.png\n")
        except Exception as e:
            f.write(f"  ✗ 图表生成失败: {e}\n")

    print(f"报告已保存到: {output_file}")
    print(f"可视化图表已生成")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description='生成代码复杂度分析报告')
    parser.add_argument('--dir', default='data/examples/', help='要分析的目录')
    parser.add_argument('--output', default='analysis_report.txt', help='输出文件路径')

    args = parser.parse_args()

    generate_report(args.dir, args.output)