# Questions and Assumptions

## 1. Questions Considered

During development, the following questions were considered:

1. Should the application support both digitally generated and scanned PDF invoices?
2. Which invoice fields are essential before an invoice can be considered for approval?
3. How should the application handle mismatched invoice totals?
4. How should duplicate invoices be identified?
5. Should invoices with missing information be approved automatically?

## 2. Assumptions Made

As no further clarification was available, the following assumptions were made:

- The first version accepts PDF invoices only.
- Digitally generated PDFs with selectable text are supported.
- Vendor name, invoice number, invoice date, due date, subtotal, GST and total are treated as required fields.
- Subtotal plus GST should equal the invoice total.
- Vendor name and invoice number together are used to identify duplicate invoices.
- Missing required information, duplicate invoices or mismatched totals require human review.
- The application is a prototype for invoice review and does not make payment decisions or process payments.

## 3. Open Questions

The following points would need clarification before developing a production-ready system:

- What OCR technology should be used for scanned invoices?
- Are there additional tax rules or validation requirements?
- How long should duplicate invoice records be retained?
- Should invoice information be stored in a database?
- What security and privacy requirements apply to supplier documents?
- Should the application integrate with an existing accounts or payment system?

## 4. Current Scope

The current prototype focuses on PDF upload, text extraction, basic invoice validation, duplicate checking within the current application session and human-review recommendations.

It does not automatically approve invoices or initiate payments.