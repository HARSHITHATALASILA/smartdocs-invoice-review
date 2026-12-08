# SmartDocs Invoice Review – Verification Log

## Testing Environment
- Application: SmartDocs Invoice Review
- Framework: Streamlit
- Language: Python
- PDF Extraction: PyMuPDF
- Testing Date: 08 December 2026

## Test Cases

| Test | Invoice Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Normal invoice with matching totals | Ready for human approval | Ready for human approval | PASS |
| 2 | Invoice with incorrect total (₹4,500 instead of ₹4,366) | Human review required | Human review required | PASS.|
| 3 | Invoice with missing information | Human review required | Human review required | PASS|
| 4 | Duplicate invoice number and vendor | Duplicate warning | Duplicate warning displayed | NOT |PASS
| 5 | Invoice with unusual or messy formatting | Human review if extraction is incomplete |  Human review required; extraction incomplete| PASS|

## Verification Notes

- Tested PDF upload and text extraction.
- Checked vendor name, invoice number and dates.
- Verified subtotal, GST and invoice total.
- Tested an incorrect invoice total.
- Checked the application's approval recommendation.

## Known Limitations

- Scanned PDF OCR is not implemented.
- Duplicate invoice detection is not implemented.
- Extraction rules are designed around the sample invoice format.
- Different invoice layouts may require manual review.
- The application is a review prototype and does not process payments.

## AI Tool Usage

ChatGPT was used to assist with code generation, debugging, project setup, and documentation. Generated code was reviewed and tested during development.

## Next Improvements

- Add OCR for scanned invoices.
- Implement duplicate invoice detection.
- Improve extraction across different invoice layouts.
- Add more test invoices.