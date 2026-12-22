# Name: Ayush Raj | Registration No: 24E118A41
import os, re, glob, textwrap
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Inches

NAME, REG = "Ayush Raj", "24E118A41"
BASE = os.path.expanduser("~/SPU_Lab2_Ayush_Raj")
THEME = "light"          # change to "dark" for a black terminal look (uses more ink when printed)
COLS = 100               # characters per line in every image
CHUNK = 36               # max lines per image (keeps images inside one printed page)
FS = 16

T = {"light": dict(bg=(255, 255, 255), fg=(20, 20, 20), bar=(224, 224, 224), title=(60, 60, 60), num=(140, 140, 140), prompt=(0, 120, 40)),
     "dark":  dict(bg=(30, 30, 30), fg=(220, 220, 220), bar=(60, 60, 60), title=(230, 230, 230), num=(130, 130, 130), prompt=(120, 230, 120))}[THEME]

def find_font():
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
              "/usr/share/fonts/truetype/ubuntu/UbuntuMono-R.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, FS)
    return ImageFont.load_default()
FONT = find_font()
CW = FONT.getlength("M")
LH = FS + 7

def wrap(lines):
    out = []
    for l in lines:
        l = l.replace("\t", "    ")
        out.extend(textwrap.wrap(l, COLS, drop_whitespace=False, replace_whitespace=False) or [""])
    return out

def render(lines, title, path, numbered_from=None):
    h = 40 + LH * len(lines) + 24
    w = int(COLS * CW + 70)
    img = Image.new("RGB", (w, h), T["bg"])
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, 34], fill=T["bar"])
    for i, c in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        d.ellipse([14 + i * 22, 10, 26 + i * 22, 22], fill=c)
    d.text((100, 8), title, font=FONT, fill=T["title"])
    y = 46
    n = numbered_from
    for l in lines:
        x = 18
        if n is not None:
            d.text((x, y), "%4d" % n, font=FONT, fill=T["num"]); x += CW * 5; n += 1
        col = T["prompt"] if l.startswith("$ ") else T["fg"]
        d.text((x, y), l, font=FONT, fill=col)
        y += LH
    img.save(path)

def chunks(lines):
    for i in range(0, len(lines), CHUNK):
        yield i, lines[i:i + CHUNK]

def make_images(folder):
    name = os.path.basename(folder)
    code_imgs, out_imgs = [], []
    # ---- code images (one set per source file)
    files = []
    with open(os.path.join(folder, "show_code.sh")) as f:
        m = re.search(r"for f in (.*?); do", f.read())
    names = [s.strip("'") for s in m.group(1).split()]
    k = 0
    for fn in names:
        src = open(os.path.join(folder, fn), errors="replace").read().rstrip("\n").split("\n")
        for start, part in chunks(src):
            lines = wrap(part) if False else part
            p = os.path.join(folder, "code_%02d.png" % k); k += 1
            render(lines, "%s  -  %s (%s)" % (fn, NAME, REG), p, numbered_from=start + 1)
            code_imgs.append(p)
    # ---- output images
    text = open(os.path.join(folder, "output.txt"), errors="replace").read().rstrip("\n")
    lines = ["ayush@ubuntu:~/SPU_Lab2_Ayush_Raj/%s" % name, "Name: %s | Reg No: %s" % (NAME, REG), ""] + wrap(text.split("\n"))
    k = 0
    for start, part in chunks(lines):
        p = os.path.join(folder, "output_%02d.png" % k); k += 1
        render(part, "ayush@ubuntu: ~/%s" % name[:40], p)
        out_imgs.append(p)
    return code_imgs, out_imgs

def folder_key(p):
    m = re.match(r"([EQ])(\d+)_", os.path.basename(p))
    return (0 if m.group(1) == "E" else 1, int(m.group(2)))

folders = sorted([d for d in glob.glob(os.path.join(BASE, "*")) if os.path.isdir(d) and re.match(r"[EQ]\d+_", os.path.basename(d))], key=folder_key)
print("Rendering images for %d folders ..." % len(folders))
imgs = []
for f in folders:
    imgs.append(make_images(f))
    print("  done:", os.path.basename(f))

docx_in = os.path.join(BASE, "%s_%s_Lab2_Report.docx" % (NAME.replace(" ", "_"), REG))
doc = Document(docx_in)
code_i = out_i = 0
for t in doc.tables:
    if len(t.rows) != 1 or len(t.columns) != 1:
        continue
    cell = t.rows[0].cells[0]
    txt = cell.text
    kind = None
    if txt.startswith("[ Paste screenshot of the source code"):
        kind, files = "code", imgs[code_i][0]; code_i += 1
    elif txt.startswith("[ Paste screenshot of the terminal output"):
        kind, files = "out", imgs[out_i][1]; out_i += 1
    if kind is None:
        continue
    # allow the row to grow / split over pages
    trPr = t.rows[0]._tr.trPr
    if trPr is not None:
        for el in list(trPr):
            trPr.remove(el)
    p0 = cell.paragraphs[0]
    for r in list(p0.runs):
        r._r.getparent().remove(r._r)
    first = True
    for fpath in files:
        p = p0 if first else cell.add_paragraph()
        first = False
        p.add_run().add_picture(fpath, width=Inches(6.3))
docx_out = docx_in.replace("_Report.docx", "_Report_with_Screenshots.docx")
doc.save(docx_out)
print("\nNEW REPORT: " + docx_out)
