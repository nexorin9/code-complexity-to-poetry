"""
命令行接口
支持文件和目录分析
"""

import argparse
import os
import sys
from pathlib import Path
from datetime import datetime

# 添加父目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from complexity_analyzer import analyze_complexity, analyze_directory
from complexity_to_poetry import map_to_elements, generate_poem_structure
from poem_generator import PoemGenerator, generate_multiple_poems
from poem_scorer import score_poem
from config_loader import load_config, validate_config, get_config_value


def print_color(text: str, color: str = "white"):
    """
    打印带颜色的文本

    Args:
        text: 要打印的文本
        color: 颜色（white, green, yellow, blue, red, cyan, magenta）
    """
    colors = {
        "white": "\033[97m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "red": "\033[91m",
        "cyan": "\033[96m",
        "magenta": "\033[95m",
        "reset": "\033[0m"
    }

    color_code = colors.get(color, colors["white"])
    print(f"{color_code}{text}{colors['reset']}")


def analyze_file(file_path: str, style: str = "tech", count: int = 1, language: str = "en"):
    """
    分析单个文件并生成诗歌

    Args:
        file_path: 文件路径
        style: 诗歌风格
        count: 生成的诗歌数量
        language: 语言
    """
    start_time = datetime.now()

    try:
        print_color(f"\n{'='*60}", "cyan")
        print_color(f"分析文件: {file_path}", "cyan")
        print_color(f"{'='*60}", "cyan")

        # 分析复杂度
        metrics = analyze_complexity(file_path)

        print_color("\n复杂度指标:", "yellow")
        print(f"  圈复杂度: {metrics['cyclomatic_complexity']}")
        print(f"  代码行数: {metrics['lines_of_code']}")
        print(f"  函数数量: {metrics['function_count']}")

        # 转换为诗歌元素
        elements = map_to_elements(metrics)
        structure = generate_poem_structure(elements)

        # 生成诗歌
        generator = PoemGenerator(style=style, language=language)
        poems = generator.generate_multiple_poems([metrics], count)

        print_color(f"\n生成的 {count} 首诗歌 ({style} 风格, {language} 语言):", "magenta")
        print_color(f"{'-'*60}", "magenta")

        for i, poem in enumerate(poems, 1):
            print_color(f"\n[{i}] {generator._generate_title(elements)}", "green")
            print(poem)

        # 评分
        score = score_poem(poems[0], elements)
        print_color(f"\n诗歌评分: {score}/100", "blue")

        # 计算耗时
        elapsed = datetime.now() - start_time
        print_color(f"\n分析耗时: {elapsed.total_seconds():.2f} 秒", "white")

    except FileNotFoundError as e:
        print_color(f"\n错误: {e}", "red")
    except ValueError as e:
        print_color(f"\n错误: {e}", "red")
    except Exception as e:
        print_color(f"\n错误: {e}", "red")


def analyze_directory(directory: str, style: str = "tech", count: int = 1, language: str = "en"):
    """
    分析目录并生成诗歌

    Args:
        directory: 目录路径
        style: 诗歌风格
        count: 每个文件的诗歌数量
        language: 语言
    """
    start_time = datetime.now()

    try:
        print_color(f"\n{'='*60}", "cyan")
        print_color(f"分析目录: {directory}", "cyan")
        print_color(f"{'='*60}", "cyan")

        # 分析目录
        results = analyze_directory(directory)

        if not results:
            print_color("\n目录中没有找到 Python 文件", "yellow")
            return

        print_color(f"\n找到 {len(results)} 个 Python 文件:", "yellow")

        # 生成诗歌
        generator = PoemGenerator(style=style, language=language)
        all_poems = []
        total_files = len(results)

        for idx, result in enumerate(results, 1):
            metrics = result['metrics']
            elements = map_to_elements(metrics)
            structure = generate_poem_structure(elements)

            # 显示进度
            print_color(f"\n[{idx}/{total_files}] 文件: {result['filename']}", "blue")
            print(f"  圈复杂度: {metrics['cyclomatic_complexity']}")
            print(f"  代码行数: {metrics['lines_of_code']}")
            print(f"  函数数量: {metrics['function_count']}")

            poems = generator.generate_multiple_poems([metrics], count)
            all_poems.extend(poems)

        # 显示所有诗歌
        print_color(f"\n共生成 {len(all_poems)} 首诗歌 ({style} 风格, {language} 语言):", "magenta")
        print_color(f"{'-'*60}", "magenta")

        for i, poem in enumerate(all_poems, 1):
            print_color(f"\n[{i}] {generator._generate_title(map_to_elements(results[(i-1)%len(results)]['metrics']))}", "green")
            print(poem)

        # 评分
        score = score_poem(all_poems[0], map_to_elements(results[0]['metrics']))
        print_color(f"\n诗歌评分: {score}/100", "blue")

        # 计算耗时
        elapsed = datetime.now() - start_time
        print_color(f"\n分析耗时: {elapsed.total_seconds():.2f} 秒", "white")

    except FileNotFoundError as e:
        print_color(f"\n错误: {e}", "red")
    except ValueError as e:
        print_color(f"\n错误: {e}", "red")
    except Exception as e:
        print_color(f"\n错误: {e}", "red")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="Code Complexity to Poetry - 将 Python 代码复杂度转化为诗歌",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s --file simple.py
  %(prog)s --dir examples/
  %(prog)s --file simple.py --count 5
  %(prog)s --file simple.py --style romantic
  %(prog)s --dir examples/ --count 3 --style tech
        """
    )

    parser.add_argument(
        '--file',
        type=str,
        help='分析单个 Python 文件'
    )

    parser.add_argument(
        '--dir',
        type=str,
        help='分析目录中的所有 Python 文件'
    )

    parser.add_argument(
        '--count',
        type=int,
        help='生成诗歌的数量 (默认: 配置文件中的值)'
    )

    parser.add_argument(
        '--style',
        type=str,
        help='诗歌风格 (默认: 配置文件中的值)'
    )

    parser.add_argument(
        '--lang',
        type=str,
        help='语言 (默认: 配置文件中的值)'
    )

    parser.add_argument(
        '--config',
        type=str,
        help='配置文件路径 (默认: config.json)'
    )

    args = parser.parse_args()

    # 加载配置
    config = load_config(args.config)

    # 验证配置
    is_valid, errors = validate_config(config)
    if not is_valid:
        print_color(f"\n配置验证警告: {errors}", "yellow")
        print_color("将使用默认配置", "yellow")

    # 获取参数值（命令行参数覆盖配置文件）
    style = args.style if args.style else get_config_value(config, 'poem_style', 'tech')
    count = args.count if args.count else get_config_value(config, 'count', 1)
    lang = args.lang if args.lang else get_config_value(config, 'language', 'en')

    # 验证参数
    if not args.file and not args.dir:
        parser.print_help()
        print_color("\n错误: 必须指定 --file 或 --dir 参数", "red")
        sys.exit(1)

    if args.file and args.dir:
        print_color("\n错误: 不能同时使用 --file 和 --dir 参数", "red")
        sys.exit(1)

    # 执行分析
    if args.file:
        analyze_file(args.file, style=style, count=count, language=lang)
    elif args.dir:
        analyze_directory(args.dir, style=style, count=count, language=lang)


if __name__ == "__main__":
    main()