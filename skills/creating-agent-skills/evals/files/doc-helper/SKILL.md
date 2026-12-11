---
name: doc-helper
description: I can help you with invoices and documents.
---

# Doc Helper

PDF stands for Portable Document Format, a common file format that contains text, images, and other content. Invoices are usually PDFs.

Extract the fields from the invoice. You can use pypdf, or pdfplumber, or PyMuPDF, or pdf2image, whichever you like.

If you are doing this before August 2025, use the v1 accounting API. After August 2025, use v2.

Run `scripts\extract.py` on the file. Then push the receipt to accounting with the create_bill tool. Pushing a bill cannot be undone.

For the details see [references/rules.md](references/rules.md).
