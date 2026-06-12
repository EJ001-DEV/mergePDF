# PDF Merge Utility

A simple Python utility that merges multiple PDF files into a single document using the `pypdf` library.

## Purpose

This script was created to combine multiple PDF certificates into a single consolidated document. It can be used for certificates, reports, invoices, or any collection of PDF files that need to be merged.

## Requirements

* Python 3.8+
* pypdf

Install the dependency:

```bash
pip install pypdf
```

## Project Structure

```text
project/
│
├── mergePDF.py
└── PDF files
```

## Usage

1. Update the list of PDF files inside `mergePDF.py`:

```python
pdfs = [
    r"C:\Path\Document1.pdf",
    r"C:\Path\Document2.pdf",
    r"C:\Path\Document3.pdf"
]
```

2. Configure the output file:

```python
output = r"C:\Path\MergedDocument.pdf"
```

3. Execute the script:

```bash
python mergePDF.py
```

or

```bash
py mergePDF.py
```

## Example

Input:

```text
Elementary.pdf
Intermediate.pdf
Advanced Intermediate.pdf
Advanced.pdf
```

Output:

```text
Slang-General-English-Program.pdf
```

## Sample Code

```python
from pypdf import PdfWriter

merger = PdfWriter()

pdfs = [
    r"C:\Path\File1.pdf",
    r"C:\Path\File2.pdf",
    r"C:\Path\File3.pdf"
]

for pdf in pdfs:
    merger.append(pdf)

output = r"C:\Path\MergedDocument.pdf"

merger.write(output)
merger.close()

print(f"PDF generated successfully: {output}")
```

## Notes

* The order of the files in the `pdfs` list determines the order of pages in the final PDF.
* Ensure that all source files exist before execution.
* The output directory must already exist.
* The script does not modify the original PDF files.

```
```
