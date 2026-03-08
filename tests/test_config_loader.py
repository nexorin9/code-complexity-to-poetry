"""
配置加载器单元测试
"""

import os
import sys
import json
import tempfile
from pathlib import Path

# 添加 src 到路径
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from config_loader import load_config, validate_config, get_config_value, get_style_config, DEFAULT_CONFIG


class TestConfigLoader:
    """配置加载器测试类"""

    def test_load_default_config(self):
        """测试加载默认配置"""
        config = load_config()
        assert config is not None
        assert 'poem_style' in config
        assert 'count' in config
        assert 'styles' in config
        print("✓ 测试加载默认配置通过")

    def test_load_nonexistent_config(self):
        """测试加载不存在的配置文件"""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = load_config(config_path=os.path.join(tmpdir, 'nonexistent.json'))
            assert config is not None
            assert config == DEFAULT_CONFIG
            print("✓ 测试加载不存在的配置文件通过")

    def test_load_valid_config(self):
        """测试加载有效的配置文件"""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_file = os.path.join(tmpdir, 'test_config.json')
            test_config = {
                "poem_style": "romantic",
                "count": 2,
                "visualization": False,
                "color_output": False
            }

            with open(config_file, 'w', encoding='utf-8') as f:
                json.dump(test_config, f)

            config = load_config(config_path=config_file)
            assert config['poem_style'] == 'romantic'
            assert config['count'] == 2
            assert config['visualization'] is False
            assert config['color_output'] is False
            print("✓ 测试加载有效的配置文件通过")

    def test_load_invalid_json(self):
        """测试加载无效的 JSON 文件"""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_file = os.path.join(tmpdir, 'invalid.json')
            with open(config_file, 'w', encoding='utf-8') as f:
                f.write("{ invalid json }")

            config = load_config(config_path=config_file)
            assert config == DEFAULT_CONFIG
            print("✓ 测试加载无效的 JSON 文件通过")

    def test_validate_valid_config(self):
        """测试验证有效的配置"""
        config = DEFAULT_CONFIG.copy()
        is_valid, errors = validate_config(config)
        assert is_valid is True
        assert len(errors) == 0
        print("✓ 测试验证有效的配置通过")

    def test_validate_invalid_poem_style(self):
        """测试验证无效的 poem_style"""
        config = DEFAULT_CONFIG.copy()
        config['poem_style'] = 'invalid_style'
        is_valid, errors = validate_config(config)
        assert is_valid is False
        assert len(errors) > 0
        assert 'poem_style' in errors[0]
        print("✓ 测试验证无效的 poem_style 通过")

    def test_validate_invalid_output_format(self):
        """测试验证无效的 output_format"""
        config = DEFAULT_CONFIG.copy()
        config['output_format'] = 'invalid_format'
        is_valid, errors = validate_config(config)
        assert is_valid is False
        assert len(errors) > 0
        print("✓ 测试验证无效的 output_format 通过")

    def test_validate_invalid_count(self):
        """测试验证无效的 count"""
        config = DEFAULT_CONFIG.copy()
        config['count'] = -1
        is_valid, errors = validate_config(config)
        assert is_valid is False
        assert len(errors) > 0
        print("✓ 测试验证无效的 count 通过")

    def test_validate_invalid_count_type(self):
        """测试验证无效的 count 类型"""
        config = DEFAULT_CONFIG.copy()
        config['count'] = "invalid"
        is_valid, errors = validate_config(config)
        assert is_valid is False
        assert len(errors) > 0
        print("✓ 测试验证无效的 count 类型通过")

    def test_validate_invalid_visualization(self):
        """测试验证无效的 visualization"""
        config = DEFAULT_CONFIG.copy()
        config['visualization'] = "invalid"
        is_valid, errors = validate_config(config)
        assert is_valid is False
        assert len(errors) > 0
        print("✓ 测试验证无效的 visualization 通过")

    def test_validate_invalid_color_output(self):
        """测试验证无效的 color_output"""
        config = DEFAULT_CONFIG.copy()
        config['color_output'] = "invalid"
        is_valid, errors = validate_config(config)
        assert is_valid is False
        assert len(errors) > 0
        print("✓ 测试验证无效的 color_output 通过")

    def test_validate_invalid_progress(self):
        """测试验证无效的 progress"""
        config = DEFAULT_CONFIG.copy()
        config['progress'] = "invalid"
        is_valid, errors = validate_config(config)
        assert is_valid is False
        assert len(errors) > 0
        print("✓ 测试验证无效的 progress 通过")

    def test_validate_invalid_language(self):
        """测试验证无效的 language"""
        config = DEFAULT_CONFIG.copy()
        config['language'] = 'fr'
        is_valid, errors = validate_config(config)
        assert is_valid is False
        assert len(errors) > 0
        print("✓ 测试验证无效的 language 通过")

    def test_validate_valid_language(self):
        """测试验证有效的 language"""
        config = DEFAULT_CONFIG.copy()
        config['language'] = 'zh'
        is_valid, errors = validate_config(config)
        assert is_valid is True
        print("✓ 测试验证有效的 language 通过")

    def test_get_config_value(self):
        """测试获取配置值"""
        config = DEFAULT_CONFIG.copy()
        value = get_config_value(config, 'poem_style', 'tech')
        assert value == 'tech'
        print("✓ 测试获取配置值通过")

    def test_get_config_value_default(self):
        """测试获取配置值使用默认值"""
        config = DEFAULT_CONFIG.copy()
        value = get_config_value(config, 'nonexistent_key', 'default')
        assert value == 'default'
        print("✓ 测试获取配置值使用默认值通过")

    def test_get_style_config(self):
        """测试获取风格配置"""
        config = DEFAULT_CONFIG.copy()
        style_config = get_style_config(config, 'tech')
        assert style_config is not None
        assert 'adjectives' in style_config
        assert 'metaphors' in style_config
        assert 'theme' in style_config
        print("✓ 测试获取风格配置通过")

    def test_get_style_config_invalid(self):
        """测试获取无效的风格配置"""
        config = DEFAULT_CONFIG.copy()
        style_config = get_style_config(config, 'invalid_style')
        assert style_config is None
        print("✓ 测试获取无效的风格配置通过")


if __name__ == "__main__":
    test = TestConfigLoader()
    test.test_load_default_config()
    test.test_load_nonexistent_config()
    test.test_load_valid_config()
    test.test_load_invalid_json()
    test.test_validate_valid_config()
    test.test_validate_invalid_poem_style()
    test.test_validate_invalid_output_format()
    test.test_validate_invalid_count()
    test.test_validate_invalid_count_type()
    test.test_validate_invalid_visualization()
    test.test_validate_invalid_color_output()
    test.test_validate_invalid_progress()
    test.test_validate_invalid_language()
    test.test_validate_valid_language()
    test.test_get_config_value()
    test.test_get_config_value_default()
    test.test_get_style_config()
    test.test_get_style_config_invalid()
    print("\n所有配置加载器测试通过!")