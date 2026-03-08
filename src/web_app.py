"""
Web 应用模块
提供 Flask Web 界面，支持浏览器访问代码复杂度转诗歌功能
"""

import os
import sys
from pathlib import Path
from flask import Flask, render_template_string, request, jsonify
from werkzeug.utils import secure_filename

# 添加 src 目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from complexity_analyzer import analyze_complexity
from code_poem_generator import generate_code_poem
from batch_processor import analyze_multiple_projects, generate_batch_report
from poem_generator import PoemGenerator
from complexity_to_poetry import map_to_elements, generate_poem_structure

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# 创建上传目录
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# HTML 模板
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Code Complexity to Poetry</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
            padding: 30px;
        }
        h1 {
            text-align: center;
            color: #333;
            margin-bottom: 30px;
            font-size: 2.5em;
        }
        .form-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: #555;
        }
        select, input[type="text"] {
            width: 100%;
            padding: 12px;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 16px;
            transition: border-color 0.3s;
        }
        select:focus, input[type="text"]:focus {
            border-color: #667eea;
            outline: none;
        }
        .file-upload {
            border: 2px dashed #ddd;
            border-radius: 5px;
            padding: 30px;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s;
        }
        .file-upload:hover {
            border-color: #667eea;
            background: #f8f9ff;
        }
        .file-upload input[type="file"] {
            display: none;
        }
        .file-upload-text {
            color: #666;
            font-size: 14px;
        }
        button {
            width: 100%;
            padding: 15px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 5px;
            font-size: 18px;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s;
        }
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 20px rgba(102, 126, 234, 0.4);
        }
        button:disabled {
            background: #ccc;
            cursor: not-allowed;
            transform: none;
        }
        .result {
            margin-top: 30px;
            display: none;
        }
        .result.show {
            display: block;
        }
        .result h2 {
            color: #333;
            margin-bottom: 15px;
            border-bottom: 2px solid #667eea;
            padding-bottom: 10px;
        }
        .poem {
            background: #f8f9ff;
            padding: 20px;
            border-radius: 5px;
            margin-bottom: 20px;
            line-height: 1.8;
            white-space: pre-wrap;
        }
        .metrics {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-bottom: 20px;
        }
        .metric-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            border-radius: 5px;
            text-align: center;
        }
        .metric-card .label {
            font-size: 14px;
            opacity: 0.9;
            margin-bottom: 5px;
        }
        .metric-card .value {
            font-size: 24px;
            font-weight: 600;
        }
        .error {
            background: #fee;
            color: #c33;
            padding: 15px;
            border-radius: 5px;
            margin-top: 15px;
            border-left: 4px solid #c33;
        }
        .loading {
            text-align: center;
            padding: 20px;
            display: none;
        }
        .loading.show {
            display: block;
        }
        .spinner {
            border: 3px solid #f3f3f3;
            border-top: 3px solid #667eea;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 0 auto 10px;
        }
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        .download-btn {
            background: #28a745;
            margin-top: 10px;
        }
        .download-btn:hover {
            background: #218838;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Code Complexity to Poetry 🎭</h1>

        <div class="form-group">
            <label for="style">诗歌风格</label>
            <select id="style">
                <option value="tech">科技风格</option>
                <option value="romantic">浪漫风格</option>
                <option value="abstract">抽象风格</option>
                <option value="haiku">俳句风格</option>
            </select>
        </div>

        <div class="form-group">
            <label for="language">语言</label>
            <select id="language">
                <option value="en">English</option>
                <option value="zh">中文</option>
            </select>
        </div>

        <div class="form-group">
            <label>选择文件</label>
            <div class="file-upload" onclick="document.getElementById('file').click()">
                <input type="file" id="file" accept=".py" onchange="updateFileName()">
                <div class="file-upload-text">
                    📁 点击选择 Python 文件<br>
                    <span id="fileName">或拖拽文件到这里</span>
                </div>
            </div>
        </div>

        <button onclick="analyzeCode()" id="analyzeBtn">生成诗歌</button>

        <div class="loading" id="loading">
            <div class="spinner"></div>
            <p>正在分析代码复杂度并生成诗歌...</p>
        </div>

        <div class="result" id="result">
            <h2>分析结果</h2>

            <div class="metrics" id="metrics"></div>

            <h2>生成的诗歌</h2>
            <div class="poem" id="poem"></div>

            <button class="download-btn" onclick="downloadPoem()">📥 下载诗歌</button>
        </div>

        <div class="error" id="error" style="display: none;"></div>
    </div>

    <script>
        function updateFileName() {
            const fileInput = document.getElementById('file');
            const fileNameDisplay = document.getElementById('fileName');
            if (fileInput.files.length > 0) {
                fileNameDisplay.textContent = fileInput.files[0].name;
            }
        }

        function analyzeCode() {
            const fileInput = document.getElementById('file');
            const style = document.getElementById('style').value;
            const language = document.getElementById('language').value;

            if (fileInput.files.length === 0) {
                showError('请先选择一个 Python 文件');
                return;
            }

            // 显示加载状态
            document.getElementById('loading').classList.add('show');
            document.getElementById('result').classList.remove('show');
            document.getElementById('error').style.display = 'none';
            document.getElementById('analyzeBtn').disabled = true;

            const formData = new FormData();
            formData.append('file', fileInput.files[0]);
            formData.append('style', style);
            formData.append('language', language);

            fetch('/analyze', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                document.getElementById('loading').classList.remove('show');
                document.getElementById('analyzeBtn').disabled = false;

                if (data.error) {
                    showError(data.error);
                } else {
                    displayResults(data);
                }
            })
            .catch(error => {
                document.getElementById('loading').classList.remove('show');
                document.getElementById('analyzeBtn').disabled = false;
                showError('分析失败: ' + error.message);
            });
        }

        function displayResults(data) {
            // 显示指标
            const metricsContainer = document.getElementById('metrics');
            metricsContainer.innerHTML = `
                <div class="metric-card">
                    <div class="label">圈复杂度</div>
                    <div class="value">${data.metrics.cyclomatic_complexity}</div>
                </div>
                <div class="metric-card">
                    <div class="label">代码行数</div>
                    <div class="value">${data.metrics.lines_of_code}</div>
                </div>
                <div class="metric-card">
                    <div class="label">函数数量</div>
                    <div class="value">${data.metrics.function_count}</div>
                </div>
                <div class="metric-card">
                    <div class="label">类数量</div>
                    <div class="value">${data.metrics.class_count}</div>
                </div>
            `;

            // 显示诗歌
            document.getElementById('poem').textContent = data.poem;

            // 显示结果
            document.getElementById('result').classList.add('show');
        }

        function showError(message) {
            const errorDiv = document.getElementById('error');
            errorDiv.textContent = message;
            errorDiv.style.display = 'block';
        }

        function downloadPoem() {
            const poem = document.getElementById('poem').textContent;
            const filename = 'code_poem.txt';

            const blob = new Blob([poem], { type: 'text/plain' });
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = filename;
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            window.URL.revokeObjectURL(url);
        }
    </script>
</body>
</html>
"""


@app.route('/')
def index():
    """首页"""
    return render_template_string(HTML_TEMPLATE)


@app.route('/analyze', methods=['POST'])
def analyze():
    """分析代码并生成诗歌"""
    try:
        # 获取参数
        file = request.files.get('file')
        style = request.form.get('style', 'tech')
        language = request.form.get('language', 'en')

        if not file:
            return jsonify({'error': '请上传文件'})

        # 保存文件
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # 分析代码
        metrics = analyze_complexity(filepath)

        # 添加类数量
        try:
            import ast
            with open(filepath, 'r', encoding='utf-8') as f:
                code = f.read()
            tree = ast.parse(code)
            class_count = sum(1 for node in ast.walk(tree) if isinstance(node, ast.ClassDef))
            metrics['class_count'] = class_count
        except:
            metrics['class_count'] = 0

        # 生成诗歌
        generator = PoemGenerator(style=style, language=language)
        elements = map_to_elements(metrics)
        structure = generate_poem_structure(elements)
        poem = generator.generate_poem(elements, structure)

        # 清理上传文件
        try:
            os.remove(filepath)
        except:
            pass

        return jsonify({
            'metrics': metrics,
            'poem': poem
        })

    except Exception as e:
        return jsonify({'error': str(e)})


@app.route('/batch-analyze', methods=['POST'])
def batch_analyze():
    """批量分析"""
    try:
        # 获取参数
        style = request.form.get('style', 'tech')
        language = request.form.get('language', 'en')

        # 查找所有上传的文件
        files = request.files.getlist('files[]')
        project_list = []

        for file in files:
            if file:
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)

                project_list.append({
                    'filepath': filepath,
                    'metadata': {'name': filename}
                })

        if not project_list:
            return jsonify({'error': '请上传文件'})

        # 批量分析
        metrics_list, summary_stats = analyze_multiple_projects(project_list)

        # 生成综合诗歌
        generator = PoemGenerator(style=style, language=language)
        poems = generator.generate_multiple_poems([summary_stats], count=1)

        # 清理上传文件
        for project in project_list:
            try:
                os.remove(project['filepath'])
            except:
                pass

        return jsonify({
            'summary_stats': summary_stats,
            'poems': poems
        })

    except Exception as e:
        return jsonify({'error': str(e)})


if __name__ == '__main__':
    app.run(debug=True, port=5000)