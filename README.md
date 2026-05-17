# Image Converter

A simple CLI tool to convert, resize, and optimize images.

## Features

- Convert between JPEG, WebP, PNG, BMP, TIFF, and GIF
- Optional resize with aspect ratio preservation
- Auto-slugified filenames
- Quality optimization for output formats

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python convert.py
```

Follow the interactive prompts:
1. Enter image path
2. Choose whether to resize (y/n)
3. Select output format
4. Enter output filename (or press Enter for auto-generated name)

## Requirements

- Python 3.8+
- Pillow
- python-slugify
