"""Grostund-filter för övningsbilder: dämpad mättnad, salviagröna skuggor, krämvita högdagrar.
Användning: python3 tools/grade_photos.py <mapp med råa png/jpg>  ->  assets/ex/<namn>.webp"""
import sys, os
from PIL import Image, ImageEnhance, ImageOps
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SH, HI = (37, 55, 43), (244, 241, 230)   # --ink-grön och kräm
def grade(im):
    im = ImageOps.fit(im.convert('RGB'), (560, 420), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.72)
    im = ImageEnhance.Contrast(im).enhance(0.92)
    duo = ImageOps.colorize(ImageOps.grayscale(im), SH, HI)
    im = Image.blend(im, duo, 0.32)
    fade = Image.new('RGB', im.size, (236, 233, 220))
    return Image.blend(im, fade, 0.06)
src = sys.argv[1]
for f in sorted(os.listdir(src)):
    n, e = os.path.splitext(f)
    if e.lower() in ('.png', '.jpg', '.jpeg', '.webp'):
        out = f'{R}/assets/ex/{n}.webp'
        grade(Image.open(os.path.join(src, f))).save(out, 'WEBP', quality=64, method=6)
        print(n, os.path.getsize(out))
