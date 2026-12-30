"""Makes a 1200x630 social preview image for each blog post (Facebook, LinkedIn, WhatsApp, X).
Called by build.py. Writes assets/img/blog/<slug>.jpg and only rewrites a file when it changed.
Font: Plus Jakarta Sans (SIL Open Font License, see fonts/OFL-PlusJakartaSans.txt)."""
import io, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT = os.path.join(HERE, "fonts", "PlusJakartaSans.ttf")
W, H = 1200, 630
INK, BLUE, CYAN, WHITE, MUTED = (7, 17, 35), (0, 80, 209), (0, 177, 255), (255, 255, 255), (201, 211, 230)
PAD = 80


def font(size, weight):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_name(weight)
    return f


def wrap(draw, text, f, width):
    lines, line = [], ""
    for word in text.split():
        test = (line + " " + word).strip()
        if draw.textlength(test, font=f) <= width or not line:
            line = test
        else:
            lines.append(line); line = word
    lines.append(line)
    return lines


def render(title, category):
    im = Image.new("RGB", (W, H), INK)
    # soft blue glow in the top-right corner
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse((W - 520, -420, W + 380, 380), fill=255)
    from PIL import ImageFilter
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    im = Image.composite(Image.new("RGB", (W, H), (4, 39, 117)), im, glow)
    d = ImageDraw.Draw(im)
    # accent bar along the bottom
    d.rectangle((0, H - 10, W * 2 // 3, H), fill=BLUE)
    d.rectangle((W * 2 // 3, H - 10, W, H), fill=CYAN)

    logo = Image.open(os.path.join(ROOT, "assets", "img", "logo-white.png")).convert("RGBA")
    lw = 300; logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    im.paste(logo, (PAD, 64), logo)

    # category pill, top right
    cf = font(24, "Bold")
    label = category.upper()
    tw = d.textlength(label, font=cf)
    x1 = W - PAD; x0 = x1 - tw - 40
    d.rounded_rectangle((x0, 60, x1, 104), radius=22, fill=BLUE)
    d.text(((x0 + x1) / 2, 82), label, font=cf, fill=WHITE, anchor="mm")

    # title: largest size that fits in 4 lines
    box_w, box_top, box_bottom = W - 2 * PAD, 160, H - 130
    for size in (76, 70, 64, 58, 52, 48, 44):
        tf = font(size, "ExtraBold")
        lines = wrap(d, title, tf, box_w)
        lh = round(size * 1.18)
        if len(lines) <= 4 and len(lines) * lh <= box_bottom - box_top:
            break
    y = box_top + ((box_bottom - box_top) - len(lines) * lh) // 2
    for ln in lines:
        d.text((PAD, y), ln, font=tf, fill=WHITE)
        y += lh

    d.text((PAD, H - 92), "By Michael Adeyemi  ·  mcre8tive.com/blog", font=font(28, "Medium"), fill=MUTED)
    return im


def make(post):
    """Returns the site path of the post's preview image, writing it if it is new or changed."""
    rel = f"/assets/img/blog/{post['slug']}.jpg"
    out = os.path.join(ROOT, rel.lstrip("/"))
    buf = io.BytesIO()
    render(post["title"], post["category"]).save(buf, "JPEG", quality=88, optimize=True, progressive=True)
    data = buf.getvalue()
    if not os.path.exists(out) or open(out, "rb").read() != data:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "wb") as f:
            f.write(data)
        print("wrote", rel)
    return rel
