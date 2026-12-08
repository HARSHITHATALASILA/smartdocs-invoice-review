# SmartDocs Invoice Review

A web-based invoice extraction and verification tool built using Python and Streamlit.

## 1. Problem Statement

Invoice processing often involves manually entering supplier details, invoice numbers, dates, line items and totals. Manual processing can lead to errors and duplicate payments.

SmartDocs Invoice Review is a prototype designed to extract invoice information from PDF files, verify totals and identify invoices that require human review.

## 2. Questions and Assumptions

- The prototype accepts PDF invoices.
- The initial version focuses on digitally generated PDFs containing selectable text.
- Required invoice fields include vendor name, invoice number, invoice date, due date, subtotal, GST and total.
- Invoices with missing information or mismatched totals should be sent for human review.
- Duplicate checking uses vendor name and invoice number during the current application session.
- The application does not approve or process payments.

## 3. Features

- Upload PDF invoices.
- Extract vendor and invoice details.
- Extract invoice line items where the format is supported.
- Display extracted information.
- Verify subtotal plus GST against the invoice total.
- Detect repeated invoices during the current session.
- Recommend human review when information is missing or checks fail.
- Display the complete extracted PDF text.

## 4. Technology Stack

- Python
- Streamlit
- PyMuPDF
- Pandas
- Regular Expressions
- Hashlib

## 5. Project Structure

```text
smartdocs-invoice-review/
│
├── app.py/
│   ├── app.py
│   └── VERIFICATION_LOG.md
│
├── README.md
└── .gitignore
```

## 6. How to Run

### Install dependencies

```bash
pip install streamlit pymupdf pandas
```

### Run the application

From the project root directory:

```bash
python3 -m streamlit run app.py/app.py
```

Open the local URL provided by Streamlit in your browser.

## 7. Testing

The application was tested using sample PDF invoices covering:

1. Normal invoice with matching totals.
2. Invoice with an incorrect total.
3. Duplicate invoice.
4. Invoice with missing due date.
5. Normal invoice tested again to verify extraction and total calculation.

Detailed results are available in `VERIFICATION_LOG.md`.

## 8. Known Limitations

- OCR for scanned image-based PDFs is not implemented.
- Extraction rules are designed around the sample invoice format.
- Different invoice layouts may require manual review.
- Line-item extraction may not work reliably for every PDF layout.
- Duplicate history is maintained only during the current application session.
- This is a prototype and does not connect to a payment system.

## 9. AI Tool Usage

ChatGPT was used to assist with project setup, code generation, debugging, testing guidance and documentation. The generated code was reviewed and tested during development.

## 10. Future Improvements

- Add OCR support for scanned invoices.
- Improve extraction across different invoice formats.
- Store duplicate records persistently.
- Add more validation rules.
- Improve error handling and user experience.
- Add secure database integration.

---

**Project:** SmartDocs Invoice Review  
**Purpose:** Invoice extraction, verification and human-review support.
