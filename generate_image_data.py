"""
Run this script once locally to generate image_data.py
from the images in the images/ folder.

Usage:
    python generate_image_data.py
"""
from PIL import Image
import base64, io, os, sys

images_dir = os.path.join(os.path.dirname(__file__), 'images')

files_map = {
    'likhita1': 'likhita1.jpeg',
    'likhita2': 'likhita2.jpeg',
    'likhita3': 'likhita3.jpeg',
    'likhita4': 'likhita4.jpeg',
    'likhita5': 'likhita5.jpeg',
    'bts':      'Bts_Group_Photos_Cute.jpeg',
    'rama':     'rama.jpeg',
}

lines = ['# Auto-generated image data — do not edit by hand\n']
for key, fname in files_map.items():
    fpath = os.path.join(images_dir, fname)
    if not os.path.exists(fpath):
        print(f"WARNING: {fpath} not found, skipping.")
        lines.append(f'{key} = ""\n')
        continue
    img = Image.open(fpath)
    img.thumbnail((700, 900), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, format='JPEG', quality=82)
    b64 = base64.b64encode(buf.getvalue()).decode()
    lines.append(f'{key} = "{b64}"\n')
    print(f"  ✓ {key} ({len(b64)//1024} KB)")

out_path = os.path.join(os.path.dirname(__file__), 'image_data.py')
with open(out_path, 'w') as f:
    f.writelines(lines)

print(f"\nDone! image_data.py written ({os.path.getsize(out_path)//1024} KB)")
