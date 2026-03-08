# Code Complexity to Poetry 🎭

Transform code complexity metrics into poetry, exploring aesthetic expression of technical data.

> **An innovative project that transforms code complexity into artistic poetry**

## Features ✨

- 🔍 **Code Complexity Analysis**: Use radon library to analyze cyclomatic complexity, lines of code, function count, and class count of Python code
- 🎨 **Multi-style Poetry Generation**: Support four poetry styles: romantic, tech, abstract, haiku
- 🌐 **Multi-language Support**: Support bilingual poetry generation in Chinese and English
- 📊 **Visualization Charts**: Generate complexity distribution charts and poetry comparisons
- 📝 **Code Fragment Association**: Embed code fragments in poetry to provide code references
- 🚀 **Batch Processing**: Support batch analysis of multiple projects, generating comprehensive poetry and reports
- 💻 **Web Interface**: Provide Flask-based web interface supporting browser access
- ⚙️ **Configuration Files**: Support custom configuration files for personalized poetry generation
- 📈 **Poetry Scoring**: Automatically recommend poetry styles based on complexity
- 🧪 **Complete Testing**: 91 unit tests with comprehensive coverage

## Installation

```bash
# Clone the project
cd code-poetry

# Install dependencies
pip install -r requirements.txt
```

**Dependency List:**
- `radon>=5.0.0` - Code complexity analysis
- `matplotlib>=3.7.0` - Visualization charts
- `flask>=2.0.0` - Web application

## Usage

### Method 1: Command Line Interface (CLI)

#### Analyze a Single File

```bash
python -m src.cli --file data/examples/simple.py
```

#### Analyze a Directory

```bash
python -m src.cli --dir data/examples/
```

#### Generate Multiple Poems

```bash
python -m src.cli --dir data/examples/ --count 5
```

#### Specify Poetry Style

```bash
python -m src.cli --dir data/examples/ --style romantic
```

#### Select Language

```bash
python -m src.cli --dir data/examples/ --lang zh
```

#### Use Configuration File

```bash
python -m src.cli --dir data/examples/ --config config.json
```

### Method 2: Python API

#### Analyze a Single File

```python
from complexity_analyzer import analyze_complexity
from code_poem_generator import generate_code_poem

# Analyze code
metrics = analyze_complexity('data/examples/simple.py')

# Generate poetry
poems = generate_code_poem('data/examples/simple.py', style='tech', language='en', count=1)
```

#### Batch Analysis

```python
from batch_processor import analyze_multiple_projects, generate_batch_report

projects = [
    {'filepath': 'project1.py', 'metadata': {'name': 'Project 1'}},
    {'filepath': 'project2.py', 'metadata': {'name': 'Project 2'}}
]

metrics_list, summary_stats = analyze_multiple_projects(projects)
report = generate_batch_report(projects, 'batch_report.txt', count=2)
```

### Method 3: Web Interface

```bash
# Start Web application
python -m src.web_app

# Access browser
http://127.0.0.1:5000
```

**Web Interface Features:**
- 📤 File Upload: Support drag-and-drop or click to upload Python files
- 🎨 Style Selection: Four poetry styles (tech, romantic, abstract, haiku)
- 🌍 Language Selection: Support Chinese and English
- 📊 Real-time Analysis: Display complexity metric cards
- 📝 Poetry Display: Show generated poetry content
- 📥 Download Function: Support downloading poetry as text files

### Method 4: Python Script

```python
import sys
sys.path.insert(0, 'src')

from complexity_analyzer import analyze_complexity
from code_poem_generator import CodePoemGenerator
from complexity_to_poetry import map_to_elements, generate_poem_structure
from visualizer import plot_complexity
from poem_scorer import get_poem_recommendation

# Analyze code
metrics = analyze_complexity('data/examples/simple.py')

# Get poetry recommendation
recommendation = get_poem_recommendation(metrics)
print(f"Recommended style: {recommendation}")

# Generate poetry
generator = CodePoemGenerator(style='tech', language='en')
elements = map_to_elements(metrics)
structure = generate_poem_structure(elements)
poem = generator.generate_code_poem('data/examples/simple.py', elements, structure)

# Generate visualization
plot_complexity([metrics], 'complexity_report.png')
```

## Project Structure

```
code-poetry/
├── src/                      # Source code directory
│   ├── complexity_mapper.py  # Complexity mapping rules
│   ├── complexity_analyzer.py # Code complexity analysis tool
│   ├── complexity_to_poetry.py # Complexity to poetry element conversion
│   ├── poem_generator.py     # Poetry generation engine
│   ├── poem_scorer.py        # Poetry scoring module
│   ├── visualizer.py         # Result visualization module
│   ├── cli.py                # Command line interface
│   ├── config_loader.py      # Configuration loading module
│   ├── code_fragment_extractor.py # Code fragment extraction module
│   ├── code_poem_generator.py    # Code poetry generator
│   ├── batch_processor.py    # Batch processing module
│   └── web_app.py            # Web application module
├── templates/                # Poetry templates
│   ├── poem_template.txt     # English base template
│   ├── zh.poem.txt           # Chinese template
│   ├── tech.poem.txt         # Tech style template
│   ├── romantic.poem.txt     # Romantic style template
│   ├── abstract.poem.txt     # Abstract style template
│   └── haiku.poem.txt        # Haiku style template
├── data/                     # Data directory
│   └── examples/             # Example code
│       ├── simple.py         # Simple code example
│       ├── complex.py        # Complex code example
│       ├── very_complex.py   # Very complex code example
│       └── README.md         # Example description
├── tests/                    # Test directory
│   ├── test_complexity_analyzer.py
│   ├── test_complexity_to_poetry.py
│   ├── test_poem_generator.py
│   ├── test_visualizer.py
│   ├── test_poem_scorer.py
│   ├── test_config_loader.py
│   ├── test_multilingual.py
│   ├── test_styles.py
│   ├── test_code_fragment.py
│   ├── test_batch_processor.py
│   └── test_web_app.py
├── docs/                     # Documentation directory
├── requirements.txt          # Dependency list
├── config.json               # Configuration file
├── config.example.json       # Configuration example
├── run.py                    # Entry script
└── README.md
```

## Configuration

### Configuration File (config.json)

```json
{
  "poem_style": "tech",
  "output_format": "text",
  "visualization": true,
  "language": "en",
  "color_output": true,
  "progress": true,
  "count": 1
}
```

**Configuration Item Description:**
- `poem_style`: Poetry style (tech, romantic, abstract, haiku)
- `output_format`: Output format (text, html)
- `visualization`: Whether to generate visualization charts (true, false)
- `language`: Language (en, zh)
- `color_output`: Whether to use color output (true, false)
- `progress`: Whether to display progress (true, false)
- `count`: Number of poems to generate

### Configuration Example (config.example.json)

```json
{
  "poem_style": "romantic",
  "output_format": "text",
  "visualization": true,
  "language": "zh",
  "color_output": true,
  "progress": true,
  "count": 3
}
```

## Testing

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_complexity_analyzer.py -v

# View test coverage
python -m pytest tests/ --cov=src --cov-report=html
```

**Test Statistics:**
- Total tests: 92
- Passed: 91
- Skipped: 1
- Coverage: Comprehensive

## Examples

### Example 1: Analyze Simple Code

```bash
$ python -m src.cli --file data/examples/simple.py --style tech --count 2

🔍 Analyzing file: data/examples/simple.py

📊 Complexity metrics:
  Cyclomatic complexity: 3
  Lines of code: 29
  Function count: 3
  Class count: 0

🎨 Generating poetry (style: tech, language: en):
[Poem 1]
Simple paths wind through the code,
Clear streams of logic flow,
Compact lines in elegant design,
Simple threads in digital domain.

[Code reference: add]
Line 7: def add(a, b): return a + b

[Poem 2]
Simple paths wind through the code,
Clear streams of logic flow,
Compact lines in elegant design,
Simple threads in digital domain.

[Code reference: multiply]
Line 12: def multiply(a, b): return a * b
```

### Example 2: Batch Analysis of Multiple Projects

```bash
$ python -m src.batch_processor --projects project1,project2 --output report.txt

Starting batch analysis of 2 projects...

✓ Project 1/2: project1.py
  Cyclomatic complexity: 13
  Lines of code: 99
  Function count: 4

✓ Project 2/2: project2.py
  Cyclomatic complexity: 52
  Lines of code: 249
  Function count: 6

✓ Batch analysis report generated: report.txt

Batch processing complete!
Output file: report.txt
Generated poems: 2
```

### Example 3: Web Interface Usage

1. Start the Web application:
   ```bash
   python -m src.web_app
   ```

2. Access the browser:
   ```
   http://127.0.0.1:5000
   ```

3. Upload a Python file, select style and language

4. View the generated poetry and complexity metrics

5. Download the poetry as a text file

## Poetry Style Descriptions

### 🚀 Tech Style (Tech)
- Features: Modern, concise, tech-oriented
- Elements: Use tech-related metaphors (paths, streams, threads, domains)
- Suitable for: Technical documentation, code analysis

### 💕 Romantic Style (Romantic)
- Features: Soft, emotional, poetic
- Elements: Use romantic metaphors (breeze, stream, whisper, dreams)
- Suitable for: Emotional expression, creative projects

### 🌌 Abstract Style (Abstract)
- Features: Abstract, conceptual, artistic
- Elements: Use abstract metaphors (roads, paths, spaces, dimensions)
- Suitable for: Conceptual projects, artistic expression

### 🎋 Haiku Style (Haiku)
- Features: Concise, condensed, traditional
- Structure: 5-7-5 line format
- Suitable for: Concise expression, zen style

## Code Fragment Association

The project supports embedding code fragments in poetry to provide code references:

```python
from code_poem_generator import generate_code_poem

poems = generate_code_poem(
    'data/examples/simple.py',
    style='tech',
    language='en',
    count=1
)

# Poetry will include code references:
# [Code reference: function_name]
# Line number: code snippet
```

**Code Reference Priority:**
1. Complex functions (cyclomatic complexity >= 5)
2. All functions
3. Class definitions
4. Long lines of code
5. Import statements

## Batch Processing Features

Batch processing supports:
- Simultaneous analysis of multiple files
- Generation of comprehensive statistics
- Generation of comprehensive poetry
- Generation of detailed reports

```python
from batch_processor import generate_batch_report

report = generate_batch_report(
    project_list,
    output_file='batch_report.txt',
    count=2
)
```

## Visualization Features

Supports generating various visualization charts:

```python
from visualizer import plot_complexity, plot_poem_comparison

# Complexity distribution chart
plot_complexity(metrics_list, 'complexity_report.png')

# Poetry comparison chart
plot_poem_comparison(poems, metrics_list, 'poem_comparison.png')

# Complexity distribution histogram
plot_complexity_distribution(metrics_list, 'complexity_distribution.png')
```

## Poetry Scoring Features

Automatically recommend poetry styles based on code complexity:

```python
from poem_scorer import get_poem_recommendation

metrics = {
    'cyclomatic_complexity': 7,
    'lines_of_code': 150,
    'function_count': 5
}

recommendation = get_poem_recommendation(metrics)
# Returns: 'romantic' or 'abstract'
```

## Dependency Installation

```bash
# Install all dependencies
pip install -r requirements.txt

# Install only core dependencies
pip install radon matplotlib flask
```

## Development

```bash
# Install development dependencies
pip install pytest pytest-cov

# Run tests
python -m pytest tests/ -v

# Run tests and generate coverage report
python -m pytest tests/ --cov=src --cov-report=html
```

## License

MIT License - See LICENSE file

## Contributing

Issues and Pull Requests are welcome!

## Acknowledgments

- [radon](https://radon.readthedocs.io/) - Python code complexity analysis tool
- [matplotlib](https://matplotlib.org/) - Python plotting library
- [flask](https://flask.palletsprojects.com/) - Web framework

## Contact

For questions or suggestions, please submit an Issue.

---

**Code Complexity to Poetry** - Exploring the cross-border beauty of code and poetry 🎭

---

## Support the Author

If you find this project helpful, feel free to buy me a coffee! ☕

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| Chain | Address |
|-------|---------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
