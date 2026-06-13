import os
import re

html_path = r"d:\sentinel-x1\gui\sentinel-x-gui.html"
b64_path = r"d:\sentinel-x1\gui\threat_base64.txt"

with open(b64_path, 'r', encoding='utf-16') as f:
    # Powershell Out-File uses utf-16 by default
    b64_str = f.read().replace('\n', '').replace('\r', '')

with open(html_path, 'r', encoding='utf-8') as f:
    html_content = f.read()

# Replace the src with base64
html_content = re.sub(r'src="threat\.mp3"', f'src="data:audio/mp3;base64,{b64_str}"', html_content)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Injected base64 audio into HTML successfully.")
