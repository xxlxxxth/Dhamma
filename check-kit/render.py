"""Render one PDF page into two overlapping halves for reading.
Usage: python3 render.py <book: ba|l3> <pdf_page>
Writes img/<book>_<page>_a.png (top) and img/<book>_<page>_b.png (bottom).
"""
import sys, os, subprocess, glob

BOOKS = {'ba': 'ba_book.pdf', 'l3': 'l3_book.pdf'}

def find_pdf(book):
    want = BOOKS[book]
    for root in ('.', '..', '/mnt/user-data/uploads', os.path.expanduser('~')):
        p = os.path.join(root, want)
        if os.path.exists(p):
            return p
    hits = glob.glob('**/' + want, recursive=True)
    if hits:
        return hits[0]
    sys.exit(f'Cannot find {want}. Put the PDF next to this script and name it {want}.')

def main():
    book, page = sys.argv[1], int(sys.argv[2])
    pdf = find_pdf(book)
    os.makedirs('img', exist_ok=True)
    base = f'img/{book}_{page:03d}'
    tmp = base + '_full'
    try:
        subprocess.run(['pdftoppm', '-r', '170', '-gray', '-f', str(page), '-l', str(page),
                        '-singlefile', '-png', pdf, tmp], check=True)
        from PIL import Image
        im = Image.open(tmp + '.png')
    except (FileNotFoundError, subprocess.CalledProcessError):
        import fitz  # PyMuPDF fallback
        from PIL import Image
        doc = fitz.open(pdf)
        pix = doc[page - 1].get_pixmap(dpi=170, colorspace=fitz.csGRAY)
        pix.save(tmp + '.png')
        im = Image.open(tmp + '.png')
    w, h = im.size
    im.crop((0, 0, w, h // 2 + 40)).save(base + '_a.png')
    im.crop((0, h // 2 - 40, w, h)).save(base + '_b.png')
    os.remove(tmp + '.png')
    print(base + '_a.png', base + '_b.png')

if __name__ == '__main__':
    main()
