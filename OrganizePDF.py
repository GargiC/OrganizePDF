import tkinter as tk
from tkinter import filedialog
from PyPDF2 import PdfReader, PdfWriter

# Load an existing PDF
file_path = filedialog.askopenfilename(
    title="Select a PDF file",
    filetypes=[("PDF files", "*.pdf")]
)

# Check if a file was selected
if file_path:
    reader = PdfReader(file_path)
    num_pages = len(reader.pages)
    print(f"PDF loaded: {file_path}")
    print(f"Number of pages: {num_pages}")
else:
    print("No file selected.")
writer = PdfWriter()

while True:
    try:
        user_input = int(input("Enter a positive integer: "))
        if user_input > 0:
            print(f"Valid input: {user_input}")
            break
        else:
            print("Please enter a number greater than 0.")
    except ValueError:
        print("That's not a valid integer. Please try again.")


# Get the nth page (index starts at 0, so page n is index (n-1))
page_ToBeFirst = reader.pages[user_input]

# Add the nth page to the beginning of the new PDF
writer.add_page(page_ToBeFirst)

# Add the rest of the pages (skipping the 5th page)
for i in range(len(reader.pages)):
    if i != user_input:
        writer.add_page(reader.pages[i])

# Save the new PDF
with open("OutputPDFFileName.pdf", "wb") as output_pdf:
    writer.write(output_pdf)

print("PDF modified successfully!")
