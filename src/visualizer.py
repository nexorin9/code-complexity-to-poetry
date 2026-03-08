"""
结果可视化模块
生成复杂度指标的简单可视化图表
"""

import matplotlib.pyplot as plt
import matplotlib
import os
from typing import List, Dict


# 设置 matplotlib 后端
matplotlib.use('Agg')


def plot_complexity(metrics_list: List[Dict], output_file: str = "complexity_plot.png"):
    """
    生成复杂度分布图

    Args:
        metrics_list: 复杂度指标列表
        output_file: 输出文件路径
    """
    if not metrics_list:
        print("没有数据可绘制")
        return

    # 提取数据
    filenames = [item['filename'] for item in metrics_list]
    cyclomatic_complexity = [item['metrics']['cyclomatic_complexity'] for item in metrics_list]
    lines_of_code = [item['metrics']['lines_of_code'] for item in metrics_list]
    function_count = [item['metrics']['function_count'] for item in metrics_list]

    # 创建图表
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Python Code Complexity Analysis', fontsize=16, fontweight='bold')

    # 圈复杂度分布
    ax1 = axes[0, 0]
    ax1.bar(filenames, cyclomatic_complexity, color='steelblue')
    ax1.set_ylabel('Cyclomatic Complexity', fontsize=12)
    ax1.set_title('Cyclomatic Complexity by File', fontsize=14, fontweight='bold')
    ax1.tick_params(axis='x', rotation=45, labelrotation=45)
    ax1.grid(axis='y', alpha=0.3)

    # 代码行数分布
    ax2 = axes[0, 1]
    ax2.bar(filenames, lines_of_code, color='coral')
    ax2.set_ylabel('Lines of Code', fontsize=12)
    ax2.set_title('Lines of Code by File', fontsize=14, fontweight='bold')
    ax2.tick_params(axis='x', rotation=45, labelrotation=45)
    ax2.grid(axis='y', alpha=0.3)

    # 函数数量分布
    ax3 = axes[1, 0]
    ax3.bar(filenames, function_count, color='lightgreen')
    ax3.set_ylabel('Function Count', fontsize=12)
    ax3.set_title('Function Count by File', fontsize=14, fontweight='bold')
    ax3.tick_params(axis='x', rotation=45, labelrotation=45)
    ax3.grid(axis='y', alpha=0.3)

    # 散点图：圈复杂度 vs 代码行数
    ax4 = axes[1, 1]
    scatter = ax4.scatter(lines_of_code, cyclomatic_complexity, s=100, c=function_count,
                          cmap='viridis', alpha=0.7, edgecolors='black')
    ax4.set_xlabel('Lines of Code', fontsize=12)
    ax4.set_ylabel('Cyclomatic Complexity', fontsize=12)
    ax4.set_title('Complexity Relationship', fontsize=14, fontweight='bold')
    ax4.grid(alpha=0.3)

    # 添加颜色条
    cbar = plt.colorbar(scatter, ax=ax4)
    cbar.set_label('Function Count')

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"复杂度图表已保存到: {output_file}")
    plt.close()


def plot_poem_comparison(poems: List[str], metrics_list: List[Dict], output_file: str = "poem_comparison.png"):
    """
    比较不同诗歌的复杂度

    Args:
        poems: 诗歌列表
        metrics_list: 复杂度指标列表
        output_file: 输出文件路径
    """
    if not poems or not metrics_list:
        print("没有数据可绘制")
        return

    # 提取数据
    filenames = [item['filename'] for item in metrics_list]
    cyclomatic_complexity = [item['metrics']['cyclomatic_complexity'] for item in metrics_list]

    # 创建图表
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle('Poem Complexity Comparison', fontsize=16, fontweight='bold')

    # 诗歌长度对比
    ax1 = axes[0]
    poem_lengths = [len(poem.split('\n')) for poem in poems]
    colors = ['steelblue' if c <= 10 else 'coral' if c <= 20 else 'lightgreen'
              for c in cyclomatic_complexity]

    ax1.bar(filenames, poem_lengths, color=colors)
    ax1.set_ylabel('Poem Length (lines)', fontsize=12)
    ax1.set_title('Poem Length by File', fontsize=14, fontweight='bold')
    ax1.tick_params(axis='x', rotation=45, labelrotation=45)
    ax1.grid(axis='y', alpha=0.3)

    # 复杂度 vs 诗歌长度
    ax2 = axes[1]
    ax2.scatter(cyclomatic_complexity, poem_lengths, s=100, c=colors, alpha=0.7,
                edgecolors='black')
    ax2.set_xlabel('Cyclomatic Complexity', fontsize=12)
    ax2.set_ylabel('Poem Length (lines)', fontsize=12)
    ax2.set_title('Complexity vs Poem Length', fontsize=14, fontweight='bold')
    ax2.grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"诗歌对比图表已保存到: {output_file}")
    plt.close()


def plot_complexity_distribution(metrics_list: List[Dict], output_file: str = "complexity_distribution.png"):
    """
    生成复杂度分布直方图

    Args:
        metrics_list: 复杂度指标列表
        output_file: 输出文件路径
    """
    if not metrics_list:
        print("没有数据可绘制")
        return

    # 提取数据
    cyclomatic_complexity = [item['metrics']['cyclomatic_complexity'] for item in metrics_list]
    lines_of_code = [item['metrics']['lines_of_code'] for item in metrics_list]

    # 创建图表
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle('Complexity Distribution', fontsize=16, fontweight='bold')

    # 圈复杂度分布
    ax1 = axes[0]
    ax1.hist(cyclomatic_complexity, bins=10, color='steelblue', edgecolor='black', alpha=0.7)
    ax1.set_xlabel('Cyclomatic Complexity', fontsize=12)
    ax1.set_ylabel('Frequency', fontsize=12)
    ax1.set_title('Cyclomatic Complexity Distribution', fontsize=14, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)

    # 代码行数分布
    ax2 = axes[1]
    ax2.hist(lines_of_code, bins=10, color='coral', edgecolor='black', alpha=0.7)
    ax2.set_xlabel('Lines of Code', fontsize=12)
    ax2.set_ylabel('Frequency', fontsize=12)
    ax2.set_title('Lines of Code Distribution', fontsize=14, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"复杂度分布图表已保存到: {output_file}")
    plt.close()


if __name__ == "__main__":
    # 测试可视化
    test_metrics = [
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

    print("生成复杂度图表...")
    plot_complexity(test_metrics, "test_complexity.png")

    print("\n生成复杂度分布图表...")
    plot_complexity_distribution(test_metrics, "test_complexity_dist.png")