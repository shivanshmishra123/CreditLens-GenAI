import pdfplumber
import os

def extract_text_from_pdf(pdf_path):
    """
    Takes a file path to a PDF, opens it, and extracts text page by page.
    Returns a single string containing all the extracted text.
    """
    
    # 1. Check if the file actually exists before trying to open it
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"Could not find the file at {pdf_path}")
    extracted_text = ""
    # 2. Open the PDF. We use 'with' so the file automatically closes 
    # when we are done, preventing memory leaks.
    print(f"Opening {pdf_path}...")
    with pdfplumber.open(pdf_path) as pdf:
        
        # 3. Loop through every single page in the PDF document
        total_pages = len(pdf.pages)
        print(f"Found {total_pages} pages. Extracting text...\n")
        
        for i, page in enumerate(pdf.pages):
            # extract_text() pulls the characters off the page. 
            # pdfplumber tries to keep the layout intact.
            text = page.extract_text()
            
            if text: # Sometimes pages are just images/blank, so we check if text exists
                extracted_text += text + "\n\n"
            
            # Print a progress update every 10 pages so we know it hasn't frozen
            if (i + 1) % 10 == 0:
                print(f"Processed {i + 1}/{total_pages} pages...")

    print("Extraction complete!")
    return extracted_text

# --- Testing our code ---
# This block only runs if we execute THIS file directly.
if __name__ == "__main__":
    # Make sure you put a sample PDF in your 'data' folder!
    sample_pdf_path = "../data/sample_report.pdf" 
    
    try:
        raw_text = extract_text_from_pdf(sample_pdf_path)
        
        # Print just the first 1000 characters to see if it worked, 
        # so we don't flood the terminal.
        print("\n--- Snippet of Extracted Text ---\n")
        print(raw_text[:1000]) 
        print("\n---------------------------------\n")
        
    except Exception as e:
        print(f"An error occurred: {e}")

