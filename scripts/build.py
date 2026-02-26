#!/usr/bin/env python3
"""
Build script for 26 Trades Conviction Tracker.

Reads:  src/template.html + data/baskets.json
Writes: docs/index.html (for GitHub Pages)

Usage: python3 scripts/build.py
"""

import json
import os
import sys
from datetime import datetime

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(script_dir)

    template_path = os.path.join(root, 'src', 'template.html')
    data_path = os.path.join(root, 'data', 'baskets.json')
    out_path = os.path.join(root, 'docs', 'index.html')

    for p, name in [(template_path, 'template'), (data_path, 'data')]:
        if not os.path.exists(p):
            print(f"ERROR: {name} not found at {p}")
            sys.exit(1)

    with open(template_path, 'r') as f:
        template = f.read()

    with open(data_path, 'r') as f:
        data = json.load(f)

    # Stamp the build date
    data['meta']['lastUpdated'] = datetime.now().strftime('%Y-%m-%d')

    # Write updated data back
    with open(data_path, 'w') as f:
        json.dump(data, f, indent=2)

    # Inject data into template
    data_json = json.dumps(data, indent=2)
    html = template.replace('__BASKET_DATA__', data_json)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, 'w') as f:
        f.write(html)

    baskets = len(data.get('baskets', []))
    checkins = len(data.get('checkIns', []))
    tickers = sum(len(b.get('tickers', [])) for b in data.get('baskets', []))

    print(f"✅ Built docs/index.html")
    print(f"   {baskets} baskets · {tickers} tickers · {checkins} check-ins")
    print(f"   Updated: {data['meta']['lastUpdated']}")
    print(f"   Size: {len(html):,} bytes")

if __name__ == '__main__':
    main()
