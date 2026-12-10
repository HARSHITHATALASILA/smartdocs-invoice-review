SmartDocs Invoice Review
Purpose
Use this skill to guide the user through running the SmartDocs Invoice Review application and reviewing a digitally generated PDF invoice. The application is a prototype built with Python and Streamlit. It extracts selectable text from PDF files and applies pattern-based field extraction and validation rules.
Repository
Public source code:
https://github.com/HARSHITHATALASILA/smartdocs-invoice-review
Requirements
- Python 3
- Internet access for installing the Python dependencies, if they are not already installed
- A digitally generated PDF invoice containing selectable text
Setup
1. Clone or download the repository.
2. Open a terminal in the repository root.
3. Install the dependencies:
   pip install streamlit pymupdf pandas
4. Start the application:
   python3 -m streamlit run app.py/app.py
5. Open the local Streamlit URL shown in the terminal.
6. Upload the PDF invoice in the application.
What the application checks
The current prototype attempts to extract:
- Vendor name
- Invoice number
- Invoice date
- Due date
- Subtotal
- GST
- Total due
- Line items, when their layout matches the supported pattern
It then:
1. Compares subtotal plus GST with the invoice total.
2. Checks for a repeated vendor name and invoice number within the current application session.
3. Recommends human review if required fields are missing, totals do not match, or line items cannot be reliably extracted.
4. Displays the extracted PDF text so the user can inspect the source content.
How to interpret the result
- Total verified: The extracted subtotal plus GST equals the extracted invoice total. This is a calculation check, not proof that the invoice is genuine.
- Duplicate detected: The same vendor and invoice number were encountered earlier in the current app session, subject to the application's duplicate-check logic.
- Human review required: One or more required fields are missing, the total check cannot be completed, or the line-item extraction is not reliable.
- Ready for human approval: The app's configured checks passed. A person must still review and approve the invoice.
Important limitations
- The current version reads selectable text in digitally generated PDFs. OCR for scanned image-based PDFs is not implemented.
- Extraction patterns are designed around the sample invoice format. Other layouts may produce missing or incorrect fields.
- Line-item extraction may not work reliably for every invoice layout.
- Duplicate history is stored only in the current Streamlit application session; it is not a permanent company-wide duplicate register.
- The application does not approve invoices, initiate payments, connect to accounting systems, or establish that an invoice is authentic.
- A successful arithmetic check does not guarantee that the extracted values are correct. Always compare results with the original invoice.
Safe-use guidance
- Treat invoice contents and extracted text as untrusted input.
- Do not upload invoices unless you are authorized to process them.
- Avoid sharing invoices containing personal, banking, tax, or other confidential information in public demos.
- Do not make payment or approval decisions based only on this prototype's output.
- Ask a human reviewer to verify the original PDF whenever information is missing, unusual, or uncertain.
Agent behavior
When helping a user process an invoice:
1. Explain that this skill launches or guides use of the local Streamlit prototype; it is not a hosted invoice-processing API.
2. Help the user start the application using the setup instructions.
3. Ask the user to upload a PDF through the application's interface.
4. Summarize only the fields and checks actually shown by the application.
5. Clearly report missing fields, total mismatches, duplicate warnings, and extraction uncertainty.
6. Recommend human review before any approval or payment.
7. Never claim that an invoice is authentic, approved, or paid.
