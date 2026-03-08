# 安装指南

## 系统要求

- Python 3.7 或更高版本
- pip（Python 包管理器）

## 安装步骤

### 1. 克隆或下载项目

```bash
# 如果从 Git 仓库克隆
git clone <repository-url>
cd code-poetry

# 或者直接下载压缩包并解压
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

依赖包包括：
- `radon>=5.0.0` - 代码复杂度分析
- `matplotlib>=3.7.0` - 数据可视化

### 3. 验证安装

```bash
python run.py --help
```

如果显示帮助信息，说明安装成功。

## 可选依赖

如果需要生成可视化图表，请确保已安装 matplotlib：

```bash
pip install matplotlib
```

## 常见问题

### Q: 安装时遇到权限错误

**A**: 使用 `--user` 参数安装到用户目录：

```bash
pip install -r requirements.txt --user
```

### Q: radon 安装失败

**A**: 尝试升级 pip：

```bash
python -m pip install --upgrade pip
pip install radon
```

### Q: matplotlib 安装失败

**A**: 确保系统已安装必要的系统依赖：

**Windows:**
```bash
pip install matplotlib
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install python3-tk
pip install matplotlib
```

**Linux (CentOS/RHEL):**
```bash
sudo yum install python3-tkinter
pip install matplotlib
```

## 环境配置

### 配置文件

在项目根目录创建 `config.json` 文件：

```json
{
  "poem_style": "tech",
  "output_format": "text",
  "visualization": true,
  "language": "en",
  "color_output": true,
  "count": 1,
  "progress": true
}
```

配置项说明：
- `poem_style`: 默认诗歌风格（tech, romantic, abstract, haiku）
- `output_format`: 输出格式（text, html）
- `visualization`: 是否生成可视化图表
- `language`: 语言（en, zh）
- `color_output`: 是否使用颜色输出
- `count`: 默认生成诗歌数量
- `progress`: 是否显示进度信息

## 快速开始

安装完成后，可以立即开始使用：

```bash
# 分析示例代码
python run.py --file data/examples/simple.py

# 分析整个示例目录
python run.py --dir data/examples/

# 生成多首诗歌
python run.py --dir data/examples/ --count 5

# 指定诗歌风格
python run.py --file data/examples/complex.py --style romantic
```

## 下一步

查看 [使用指南](USAGE.md) 了解更多使用方法。