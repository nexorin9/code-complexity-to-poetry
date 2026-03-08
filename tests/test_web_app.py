"""
Web 应用测试
测试 Flask Web 界面功能
"""

import pytest
import sys
from pathlib import Path

# 添加 src 目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))


class TestWebApp:
    """测试 Web 应用"""

    def test_web_app_import(self):
        """测试 Web 应用导入"""
        try:
            from web_app import app
            assert app is not None
            print("✓ Web 应用导入成功")
        except ImportError as e:
            pytest.skip(f"无法导入 web_app: {e}")

    def test_app_routes_exist(self):
        """测试路由存在"""
        try:
            from web_app import app

            # 检查路由
            routes = [rule.rule for rule in app.url_map.iter_rules()]
            assert '/' in routes
            assert '/analyze' in routes
            assert '/batch-analyze' in routes

            print("✓ 所有路由存在")
        except ImportError as e:
            pytest.skip(f"无法导入 web_app: {e}")

    def test_app_config(self):
        """测试应用配置"""
        try:
            from web_app import app

            # 检查配置
            assert app.config['UPLOAD_FOLDER'] == 'uploads'
            assert app.config['MAX_CONTENT_LENGTH'] == 16 * 1024 * 1024

            print("✓ 应用配置正确")
        except ImportError as e:
            pytest.skip(f"无法导入 web_app: {e}")

    def test_html_template(self):
        """测试 HTML 模板"""
        try:
            from web_app import HTML_TEMPLATE

            # 检查模板内容
            assert 'Code Complexity to Poetry' in HTML_TEMPLATE
            assert '诗歌风格' in HTML_TEMPLATE or 'style' in HTML_TEMPLATE.lower()
            assert '语言' in HTML_TEMPLATE or 'language' in HTML_TEMPLATE.lower()
            assert '生成诗歌' in HTML_TEMPLATE or 'generate' in HTML_TEMPLATE.lower()

            print("✓ HTML 模板包含必要内容")
        except ImportError as e:
            pytest.skip(f"无法导入 web_app: {e}")

    def test_analyze_endpoint_exists(self):
        """测试 /analyze 端点存在"""
        try:
            from web_app import app
            routes = list(app.url_map.iter_rules())

            # 检查路由
            route_rules = [rule for rule in routes if rule.endpoint == 'analyze']
            assert len(route_rules) > 0

            print(f"✓ /analyze 端点存在 - 规则: {route_rules[0].rule}")
        except ImportError as e:
            pytest.skip(f"无法导入 web_app: {e}")

    def test_batch_analyze_endpoint_exists(self):
        """测试 /batch-analyze 端点存在"""
        try:
            from web_app import app
            routes = list(app.url_map.iter_rules())

            # 检查路由
            route_rules = [rule for rule in routes if rule.endpoint == 'batch_analyze']
            assert len(route_rules) > 0

            print(f"✓ /batch-analyze 端点存在 - 规则: {route_rules[0].rule}")
        except ImportError as e:
            pytest.skip(f"无法导入 web_app: {e}")


if __name__ == '__main__':
    pytest.main([__file__, '-v'])