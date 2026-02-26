#!/usr/bin/env python3
"""
Build script for 26 Trades Conviction Tracker.
Inlines data/baskets.json into docs/index.html.

Usage: python3 scripts/build.py
"""

import json
import re
import os
import sys
from datetime import datetime

def main():
    # Find project root (parent of scripts/)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    
    data_path = os.path.join(project_root, 'data', 'baskets.json')
    html_path = os.path.join(project_root, 'docs', 'index.html')
    
    # Read data
    if not os.path.exists(data_path):
        print(f"ERROR: {data_path} not found")
        sys.exit(1)
    
    with open(data_path, 'r') as f:
        data = json.load(f)
    
    # Update lastUpdated
    data['meta']['lastUpdated'] = datetime.now().strftime('%Y-%m-%d')
    
    # Save back the updated data
    with open(data_path, 'w') as f:
        json.dump(data, f, indent=2)
    
    # Read HTML
    with open(html_path, 'r') as f:
        html = f.read()
    
    # Replace the DATA assignment
    # Match: const DATA = {...}; or const DATA = BASKET_DATA_PLACEHOLDER;
    data_str = json.dumps(data, indent=2)
    
    # Use regex to find and replace the DATA assignment
    pattern = r'const DATA = .*?;'
    # We need to handle multiline JSON, so use DOTALL
    # Find the pattern more carefully
    start_marker = 'const DATA = '
    start_idx = html.find(start_marker)
    
    if start_idx == -1:
        print("ERROR: Could not find 'const DATA = ' in index.html")
        sys.exit(1)
    
    # Find the matching semicolon after the JSON object
    # Track brace depth
    json_start = start_idx + len(start_marker)
    
    if html[json_start:json_start+20].strip().startswith('BASKET_DATA'):
        # Simple placeholder replacement
        end_idx = html.find(';', json_start) + 1
    else:
        # JSON object - find matching end
        depth = 0
        in_string = False
        escape_next = False
        i = json_start
        
        while i < len(html):
            c = html[i]
            if escape_next:
                escape_next = False
                i += 1
                continue
            if c == '\\' and in_string:
                escape_next = True
                i += 1
                continue
            if c == '"' and not escape_next:
                in_string = not in_string
            if not in_string:
                if c == '{':
                    depth += 1
                elif c == '}':
                    depth -= 1
                    if depth == 0:
                        end_idx = i + 1
                        # Skip to semicolon
                        while end_idx < len(html) and html[end_idx] in ' \n\t':
                            end_idx += 1
                        if end_idx < len(html) and html[end_idx] == ';':
                            end_idx += 1
                        break
            i += 1
    
    # Replace
    new_html = html[:start_idx] + f'const DATA = {data_str};' + html[end_idx:]
    
    with open(html_path, 'w') as f:
        f.write(new_html)
    
    print(f"✅ Built docs/index.html")
    print(f"   Data: {len(data['baskets'])} baskets, {len(data['checkIns'])} check-ins")
    print(f"   Last updated: {data['meta']['lastUpdated']}")
    print(f"   HTML size: {len(new_html):,} bytes")

if __name__ == '__main__':
    main()
