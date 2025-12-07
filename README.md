# Lab Record Generator

A Python script that automatically generates a professional PDF lab record from your code files.

## What It Does

This tool scans your code files (Java, Python, C++) and compiles them into a formatted PDF document with:
- A clean header and page numbers
- Each file as a separate experiment
- Syntax-highlighted code blocks
- Space for writing outputs manually

## Setup

1. Install Python 3.x if you haven't already

2. Install the required library:
```bash
pip install fpdf
```

Or use the requirements file:
```bash
pip install -r requirements.txt
```

## Usage

1. Place your code files in the `code_files` folder (it will be created automatically if it doesn't exist)
   - Supported formats: `.java`, `.py`, `.cpp`

2. Run the script:
```bash
python main.py
```

3. Find your generated PDF as `Lab_Record.pdf` in the same directory

## Example

```
your-project/
├── main.py
├── code_files/
│   ├── Test.java
│   ├── experiment2.py
│   └── program3.cpp
└── Lab_Record.pdf (generated)
```

## Output

The generated PDF includes:
- Title: "Practical Lab Record"
- Each code file on a separate page
- Filename as the experiment title
- Code in a gray box with monospace font
- Empty output box for manual notes

## Troubleshooting

**"Library 'fpdf' missing"** - Run `pip install fpdf`

**"No files found"** - Make sure your code files are in the `code_files` folder with supported extensions

**Encoding errors** - The script uses UTF-8 encoding, ensure your code files are saved in UTF-8 format
