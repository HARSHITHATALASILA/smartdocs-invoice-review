
import streamlit as st
import fitz
import re
import hashlib
import pandas as pd
from decimal import Decimal

st.set_page_config(
    page_title="SmartDocs Invoice Review",
    page_icon="📄",
    layout="wide"
)

st.title("📄 SmartDocs Invoice Review")
st.write("Upload an invoice to extract and verify its information.")


def extract_field(text, pattern):
    match = re.search(
        pattern,
        text,
        re.IGNORECASE | re.MULTILINE
    )
    return match.group(1).strip() if match else "Not found"


def extract_amount(text, label_pattern):
    pattern = (
        r"^\s*" + label_pattern
        + r"\s*[:\n]?\s*[₹$]?\s*([\d,]+(?:\.\d{2})?)"
    )
    match = re.search(
        pattern,
        text,
        re.IGNORECASE | re.MULTILINE
    )
    return match.group(1) if match else "Not found"


def to_decimal(value):
    if value == "Not found":
        return None
    try:
        return Decimal(value.replace(",", ""))
    except Exception:
        return None


def extract_line_items(text):
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    items = []

    for i in range(1, len(lines) - 2):
        quantity = lines[i]
        unit_price = lines[i + 1]
        line_total = lines[i + 2]
        description = lines[i - 1]

        if (
            re.fullmatch(r"\d+", quantity)
            and re.fullmatch(r"[\d,]+\.\d{2}", unit_price)
            and re.fullmatch(r"[\d,]+\.\d{2}", line_total)
            and description.lower() not in [
                "description", "subtotal", "gst",
                "total due", "unit price", "line total"
            ]
        ):
            items.append({
                "Description": description,
                "Quantity": int(quantity),
                "Unit Price": float(unit_price.replace(",", "")),
                "Line Total": float(line_total.replace(",", ""))
            })

    return items
if "processed_invoices" not in st.session_state:
    st.session_state.processed_invoices = set()


uploaded_file = st.file_uploader(
    "Upload your invoice",
    type=["pdf"]
)

if uploaded_file:

    st.success("Invoice uploaded successfully!")
    st.write("File name:", uploaded_file.name)

    pdf_document = fitz.open(
        stream=uploaded_file.getvalue(),
        filetype="pdf"
    )

    extracted_text = ""

    for page in pdf_document:
        extracted_text += page.get_text() + "\n"

    if extracted_text.strip():

        vendor = extract_field(
            extracted_text, r"^Vendor:\s*(.+)$"
        )

        invoice_number = extract_field(
            extracted_text, r"^Invoice Number:\s*(.+)$"
        )


        invoice_key = (
            vendor.strip().lower()
            + "|"
            + invoice_number.strip().lower()
        )

        file_hash = hashlib.sha256(
            uploaded_file.getvalue()
        ).hexdigest()

        if "seen_uploads" not in st.session_state:
            st.session_state.seen_uploads = set()

        duplicate_found = (
            invoice_key in st.session_state.processed_invoices
            and file_hash not in st.session_state.seen_uploads
        )

        st.session_state.seen_uploads.add(file_hash)

        if duplicate_found:
            st.error(
                "Duplicate invoice detected! Human review required."
            )
        else:
            st.session_state.processed_invoices.add(invoice_key)

        invoice_date = extract_field(
            extracted_text, r"^Invoice Date:\s*(.+)$"
        )

        due_date = extract_field(
            extracted_text, r"^Due Date:\s*(.+)$"
        )

        subtotal = extract_amount(
            extracted_text, r"Subtotal"
        )

        gst = extract_amount(
            extracted_text, r"GST(?:\s*\(\d+%\))?"
        )

        total = extract_amount(
            extracted_text, r"Total Due"
        )

        st.subheader("Extracted Invoice Details")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Vendor Name**")
            st.info(vendor)

            st.write("**Invoice Number**")
            st.info(invoice_number)

            st.write("**Invoice Date**")
            st.info(invoice_date)

        with col2:
            st.write("**Due Date**")
            st.info(due_date)

            st.write("**Subtotal**")
            st.info(subtotal)

            st.write("**GST**")
            st.info(gst)

        st.subheader("Invoice Total")
        st.metric("Total Amount", total)

        st.divider()

        st.subheader("Invoice Line Items")

        line_items = extract_line_items(extracted_text)

        if line_items:
            st.dataframe(
                pd.DataFrame(line_items),
                use_container_width=True,
                hide_index=True
            )
        else:
            st.warning(
                "Line items could not be reliably extracted. "
                "Please review the invoice manually."
            )

        st.divider()

        st.subheader("Total Verification")

        subtotal_value = to_decimal(subtotal)
        gst_value = to_decimal(gst)
        total_value = to_decimal(total)

        amounts_match = False

        if (
            subtotal_value is not None
            and gst_value is not None
            and total_value is not None
        ):
            calculated_total = subtotal_value + gst_value

            st.write(
                f"Subtotal + GST = {calculated_total:,.2f}"
            )

            st.write(
                f"Invoice Total = {total_value:,.2f}"
            )

            if calculated_total == total_value:
                amounts_match = True
                st.success("Total verified! The amounts match.")
            else:
                st.error("Total mismatch! Human review is required.")
        else:
            st.warning(
                "Unable to verify all amounts. "
                "Human review is required."
            )

        st.divider()

        st.subheader("Approval Recommendation")

        required_fields = [
            vendor, invoice_number, invoice_date,
            due_date, subtotal, gst, total
        ]

        all_fields_found = all(
            value != "Not found"
            for value in required_fields
        )

        if all_fields_found and amounts_match and line_items:
            st.success(
                "Ready for human approval: required fields "
                "and total calculation passed the checks."
            )
        else:
            st.warning(
                "Human review required before approval. "
                "Some information is missing or could not "
                "be verified."
            )

        with st.expander("View Complete Extracted Text"):
            st.text_area(
                "PDF Content",
                extracted_text,
                height=300
            )

    else:
        st.warning(
            "No selectable text found. "
            "This PDF may be scanned and require OCR."
        )
