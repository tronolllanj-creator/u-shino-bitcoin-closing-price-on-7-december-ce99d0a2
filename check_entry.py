#!/usr/bin/env python3
import sys
import os
import re

def fail(msg):
    print(f"Error: {msg}", file=sys.stderr)
    sys.exit(1)

def main():
    if len(sys.argv) > 1:
        target_dir = sys.argv[1]
    else:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        default_out = os.path.join(script_dir, 'out')
        if os.path.isdir(default_out):
            target_dir = default_out
        else:
            target_dir = '/output'

    file_path = os.path.join(target_dir, 'entry.txt')

    if not os.path.isfile(file_path):
        fail(f"entry.txt not found in {target_dir}")

    try:
        with open(file_path, 'rb') as f:
            content_bytes = f.read()
    except Exception as e:
        fail(f"Failed to read file: {e}")

    if not content_bytes.endswith(b'\n'):
        fail("File does not end with a newline")

    if content_bytes.endswith(b'\r\n'):
        stripped_bytes = content_bytes[:-2]
    else:
        stripped_bytes = content_bytes[:-1]

    if b'\n' in stripped_bytes or b'\r' in stripped_bytes:
        fail("File contains more than one line")

    try:
        text = stripped_bytes.decode('utf-8')
    except UnicodeDecodeError:
        fail("File content is not valid UTF-8")

    length = len(text)
    if not (1 <= length <= 240):
        fail(f"Invalid length {length} (must be 1 to 240 characters)")

    if not text.strip():
        fail("Text consists only of whitespace")

    price_pattern = r'\$[0-9]{1,3}(?:,[0-9]{3})+'
    prices = re.findall(price_pattern, text)

    if len(prices) != 1:
        fail(f"Found {len(prices)} dollar prices of the form $NN,NNN (expected exactly 1)")

    price = prices[0]

    print(f"OK: {length} chars, price {price}")

if __name__ == '__main__':
    main()
