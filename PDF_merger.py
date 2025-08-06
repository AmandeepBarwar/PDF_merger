from PyPDF2 import PdfWriter

merger = PdfWriter()

PDFs = []

n = int(input("How many PDFs you want to get merged: "))
for i in range(0, n):
    name = (input(f"name of {i + 1} PDF"))
    PDFs.append(name)

for pdf in PDFs:
    merger.append(pdf)

merger.write("merged-pdf.pdf")
merger.close()