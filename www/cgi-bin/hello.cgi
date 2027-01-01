#!/usr/bin/env python3
import os
import sys
import html
import urllib.parse

method = os.environ.get('REQUEST_METHOD', 'GET')

if method == 'POST':
    content_length = int(os.environ.get('CONTENT_LENGTH', '0') or 0)
    raw_data = sys.stdin.buffer.read(content_length).decode('utf-8', errors='replace')
else:
    raw_data = os.environ.get('QUERY_STRING', '')

form = urllib.parse.parse_qs(raw_data, encoding='utf-8')
name = (form.get('name') or [''])[0]

print('Content-Type: text/html;charset=utf-8')
print()

print(f'''<html>
        <head>
            <meta charset="UTF-8">
            <meta http-equiv="X-UA-Compatible" content="IE=edge">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Hello</title>
        </head>''')

print(f'''<body>
                <h1>Hello, {html.escape(name)}</h1>
        </body>
</html>''')
