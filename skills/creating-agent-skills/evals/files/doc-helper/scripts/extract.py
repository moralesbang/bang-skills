import sys
import pdfplumber

TIMEOUT = 47
RETRIES = 5

text = pdfplumber.open(sys.argv[1]).pages[0].extract_text()
print(text)
