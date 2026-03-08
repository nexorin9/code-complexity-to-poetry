"""
配置文件加载模块
加载和验证用户自定义配置
"""

import json
import os
from typing import Dict, Any, Optional


DEFAULT_CONFIG = {
    "poem_style": "tech",
    "output_format": "text",
    "visualization": True,
    "language": "en",
    "color_output": True,
    "count": 1,
    "progress": True,
    "default_style": "tech",
    "styles": {
        "tech": {
            "adjectives": ["smooth", "focused", "clean", "elegant"],
            "metaphors": ["beam", "road", "path", "thread"],
            "theme": "technology"
        },
        "romantic": {
            "adjectives": ["gentle", "passionate", "deep", "emotional"],
            "metaphors": ["love", "heart", "soul", "dream"],
            "theme": "romance"
        },
        "abstract": {
            "adjectives": ["mysterious", "philosophical", "profound", "abstract"],
            "metaphors": ["universe", "void", "existence", "consciousness"],
            "theme": "philosophy"
        },
        "haiku": {
            "adjectives": ["brief", "simple", "natural", "peaceful"],
            "metaphors": ["season", "nature", "moment", "change"],
            "theme": "nature"
        }
    },
    "output_options": {
        "text": {
            "format": "text",
            "filename": "output.txt"
        },
        "html": {
            "format": "html",
            "filename": "output.html"
        }
    }
}


def load_config(config_path: Optional[str] = None) -> Dict[str, Any]:
    """
    加载配置文件

    Args:
        config_path: 配置文件路径，默认为项目根目录的 config.json

    Returns:
        dict: 配置字典
    """
    if config_path is None:
        # 默认路径：项目根目录的 config.json
        config_path = os.path.join(os.path.dirname(__file__), '..', 'config.json')

    # 如果配置文件不存在，使用默认配置
    if not os.path.exists(config_path):
        print(f"配置文件不存在: {config_path}, 使用默认配置")
        return DEFAULT_CONFIG.copy()

    # 读取配置文件
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
    except json.JSONDecodeError as e:
        print(f"配置文件格式错误: {e}, 使用默认配置")
        return DEFAULT_CONFIG.copy()

    # 合并配置（用户配置覆盖默认配置）
    merged_config = DEFAULT_CONFIG.copy()
    merged_config.update(config)

    return merged_config


def validate_config(config: Dict[str, Any]) -> tuple[bool, list[str]]:
    """
    验证配置

    Args:
        config: 配置字典

    Returns:
        tuple: (是否有效, 错误信息列表)
    """
    errors = []

    # 检查 poem_style
    if 'poem_style' in config:
        if config['poem_style'] not in config.get('styles', {}):
            errors.append(f"无效的 poem_style: {config['poem_style']}")

    # 检查 output_format
    if 'output_format' in config:
        if config['output_format'] not in config.get('output_options', {}):
            errors.append(f"无效的 output_format: {config['output_format']}")

    # 检查 count
    if 'count' in config:
        if not isinstance(config['count'], int) or config['count'] <= 0:
            errors.append(f"count 必须是正整数: {config['count']}")

    # 检查 visualization
    if 'visualization' in config:
        if not isinstance(config['visualization'], bool):
            errors.append(f"visualization 必须是布尔值: {config['visualization']}")

    # 检查 color_output
    if 'color_output' in config:
        if not isinstance(config['color_output'], bool):
            errors.append(f"color_output 必须是布尔值: {config['color_output']}")

    # 检查 progress
    if 'progress' in config:
        if not isinstance(config['progress'], bool):
            errors.append(f"progress 必须是布尔值: {config['progress']}")

    # 检查 language
    if 'language' in config:
        if config['language'] not in ['en', 'zh']:
            errors.append(f"language 必须是 'en' 或 'zh': {config['language']}")

    return len(errors) == 0, errors


def get_config_value(config: Dict[str, Any], key: str, default: Any = None) -> Any:
    """
    获取配置值

    Args:
        config: 配置字典
        key: 配置键
        default: 默认值

    Returns:
        配置值或默认值
    """
    return config.get(key, default)


def get_style_config(config: Dict[str, Any], style: str) -> Optional[Dict[str, Any]]:
    """
    获取指定风格的配置

    Args:
        config: 配置字典
        style: 风格名称

    Returns:
        风格配置字典或 None
    """
    styles = config.get('styles', {})
    return styles.get(style)


if __name__ == "__main__":
    # 测试配置加载
    config = load_config()
    print("配置加载成功:")
    print(f"  poem_style: {config['poem_style']}")
    print(f"  output_format: {config['output_format']}")
    print(f"  visualization: {config['visualization']}")
    print(f"  count: {config['count']}")
    print(f"  styles: {list(config['styles'].keys())}")

    # 测试验证
    is_valid, errors = validate_config(config)
    print(f"\n配置验证: {'通过' if is_valid else '失败'}")
    if errors:
        print(f"错误: {errors}")