import os, re, sys
page = sys.argv[1]
base = os.path.dirname(page)
html = open(page, encoding="utf-8").read()
links = re.findall(r'(?:href|src)="([^"]+)"', html)
bad = 0
for link in links:
    if link.startswith(("http", "#", "mailto:")):
        print("SKIP (external) ", link)
    elif os.path.exists(os.path.join(base, link)):
        print("OK ", link)
    else:
        print("BROKEN", link)
        bad += 1
print("Total links:", len(links), "| Broken:", bad)
