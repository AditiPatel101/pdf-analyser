# PDF Analyser

A simple Python-based tool to analyse PDF files, extract metadata, and retrieve text content.

## Features

- **Metadata Extraction**: View Author, Title, Creator, Producer, and Subject.
- **Page Counting**: Automatically counts the number of pages.
- **Text Extraction**: Extract text from all pages or a limited number of pages.
- **CLI Interface**: Easy-to-use command line interface.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/pdf-analyser.git
   cd pdf-analyser
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

You can run the tool using `python -m pdf_analyser`.

### Get PDF Information

```bash
python -m pdf_analyser info path/to/your/document.pdf
```

### Extract Text

```bash
python -m pdf_analyser extract path/to/your/document.pdf
```

To limit the number of pages:
```bash
python -m pdf_analyser extract path/to/your/document.pdf --max-pages 5
```

## Running Tests

```bash
pytest
```
