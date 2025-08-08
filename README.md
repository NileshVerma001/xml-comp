# XML File Comparator

A tool to compare two XML files and identify common and unique tags.

## Features

- **Optimized for large files** (50,000+ lines)
- **Memory-efficient parsing** using iterparse
- **Web interface** for easy file upload
- **Real-time console logging**
- **Three comparison results**:
  1. Common tags in both files
  2. Tags only in File A
  3. Tags only in File B

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the web application:
```bash
python app.py
```

3. Open browser to `http://localhost:5000`

## Command Line Usage

```bash
python xml_comparator.py file_a.xml file_b.xml
```

## Optimization Features

- **Stream processing**: Uses `iterparse` for memory efficiency
- **Set operations**: Fast comparison using Python sets
- **Memory cleanup**: Elements cleared during parsing
- **Progress logging**: Real-time processing updates