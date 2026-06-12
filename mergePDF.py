from pypdf import PdfWriter

merger = PdfWriter()

pdfs = [
    r"C:\Backup Rafael\Documents offline\Certificates\programs\Slang certificate-Rafael Eduardo Jorge Caceres-Elementary.pdf",
    r"C:\Backup Rafael\Documents offline\Certificates\programs\Slang certificate-Rafael Eduardo Jorge Caceres-Intermediate.pdf",
    r"C:\Backup Rafael\Documents offline\Certificates\programs\Slang certificate-Rafael Eduardo Jorge Caceres-Advanced Intermediate.pdf",
    r"C:\Backup Rafael\Documents offline\Certificates\programs\Slang certificate-Rafael Eduardo Jorge Caceres-Advanced.pdf"
]

for pdf in pdfs:
    merger.append(pdf)

output = r"C:\Backup Rafael\Documents offline\Certificates\programs\Slang-General-English-Program.pdf"

merger.write(output)
merger.close()

print(f"PDF generado correctamente: {output}")