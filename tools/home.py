"""Fill in the home page (src/home.html) from the product files, so names, prices and pictures match each product page.

Markers in src/home.html:
  <!--tile:slug-->    a product tile (picture, name, one line, price) linking to /products/slug/
  <!--cover:slug-->   a book cover with its name and one line, for the Create your own strip
  <!--mini:slug-->    a small row with a thumbnail, name and price
  <!--reviews:N-->    the newest N book reviews (<!--reviews:N:S--> skips the newest S)
  <!--book:slug-->    a cover standing on the bookshop shelf, with a handwritten shelf note, name and price
  <!--pic:slug:/img/x.jpg-->  a product photo with its name and price under it
  <!--row:slug|text-->  a small row (thumbnail, name, Rebecca's line, price) for the Reading Corner picks
  <!--bookimg:slug|alt-->  the book as a real-looking standing book (img/mockups), cropped to the book
  <!--price:slug-->   just the price
  Markers for book, mini, pic and row take "|your own line" at the end to replace the product's short line.
  <!--featured-->     the newest review, large, with its Pinterest picture and excerpt
  <!--hello-->        the handwritten "welcome" (the same strokes as the desk's welcome)
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOCK_KEYS = {'little-words-archive': 'little-words', 'year-of-being': 'year-of-being-8'}
e = lambda t: html.escape(str(t or ''), quote=True)


def product(slug):
    path = os.path.join(ROOT, 'content', 'sales', slug + '.json')
    if not os.path.exists(path):
        raise SystemExit(f'src/home.html names {slug}, but content/sales/{slug}.json does not exist')
    return json.load(open(path, encoding='utf-8'))


def price(p):
    return f'£{float(p["price"]):.2f}' if p.get('price') else ''


def mock_path(slug):
    """The standing-book mockup (img/mockups/<key>.webp, 1000x1000, cut out, every book on the same floor line), or ''."""
    key = MOCK_KEYS.get(slug, slug)
    return f'/img/mockups/{key}.webp' if os.path.exists(os.path.join(ROOT, 'img', 'mockups', key + '.webp')) else ''


def book_img(slug, alt='', cls='bm'):
    """A real-looking book: the mockup cropped tight to the book (spine edge and pages included).
    Falls back to the flat cover when there is no mockup yet."""
    p = product(slug)
    src = mock_path(slug)
    if not src:
        img = (p.get('hero') or [''])[0]
        return f'<span class="{cls} flat"><img src="{e(img)}" alt="{e(alt)}" loading="lazy"></span>'
    from PIL import Image
    a = Image.open(os.path.join(ROOT, src.lstrip('/'))).split()[-1].point(lambda v: 255 if v > 250 else 0)
    l, t, r, b = a.getbbox()
    w, h = r - l, b - t
    style = f'aspect-ratio:{w}/{h};--iw:{100000 / w:.2f}%;--il:{-100 * l / w:.2f}%;--it:{-100 * t / w:.2f}%'
    return f'<span class="{cls}" style="{style}"><img src="{e(src)}" alt="{e(alt)}" loading="lazy"></span>'


def tile(slug):
    p = product(slug)
    img, alt = (p.get('hero') or ['', ''])[:2]
    book = ' book' if p.get('kind') == 'book' else ''
    return (f'<a class="tile" href="/products/{e(slug)}/"><span class="ph{book}"><img src="{e(img)}" alt="{e(alt)}" loading="lazy"></span>'
            f'<span class="nm">{e(p["name"])}</span><span class="ln">{e(p.get("card"))}</span><span class="pr">{price(p)}</span></a>')


def cover(slug):
    p = product(slug)
    img, alt = (p.get('hero') or ['', ''])[:2]
    name = re.sub(r'^The Storymaker’s ', '', p['name'])
    return (f'<a href="/products/{e(slug)}/"><img src="{e(img)}" alt="{e(alt)}" loading="lazy">'
            f'<b>{e(name)}</b><span>{e(p.get("card"))} {price(p)}</span></a>')


def mini(slug, text=None):
    p = product(slug)
    img, alt = (p.get('hero') or ['', ''])[:2]
    pic = book_img(slug) if p.get('kind') == 'book' else f'<img src="{e(img)}" alt="" loading="lazy">'
    return (f'<li><a href="/products/{e(slug)}/">{pic}'
            f'<span class="n">{e(p["name"])}<small>{e(text or p.get("card"))}</small></span><span class="p">{price(p)}</span></a></li>')


def newest(posts):
    return sorted(posts, key=lambda p: p.get('date') or '', reverse=True)


def split_title(t):
    parts = t.split(': ', 1)
    if len(parts) < 2:
        return t, ''
    head, tail = parts
    return re.sub(r' Review$', '', head), tail[:1].upper() + tail[1:]


def book(slug, text=None):
    p = product(slug)
    img, alt = (p.get('hero') or ['', ''])[:2]
    ds = f'<span class="ds">{e(text)}</span>' if text else ''
    m = mock_path(slug)
    cv = (f'<span class="cv mock"><img src="{e(m)}" alt="{e(alt)}" loading="lazy" width="1000" height="1000"></span>' if m
          else f'<span class="cv"><img src="{e(img)}" alt="{e(alt)}" loading="lazy"></span>')
    return (f'<li><a class="bk" href="/products/{e(slug)}/">{cv}'
            f'<span class="talk">{e(p.get("card"))}</span><span class="nm">{e(p["name"])}</span>{ds}<span class="pr">{price(p)}</span></a></li>')


def row(slug, text=None):
    p = product(slug)
    img = (p.get('hero') or [''])[0]
    return (f'<a class="row" href="/products/{e(slug)}/">{book_img(slug)}'
            f'<span class="n">{e(p["name"])}<small>{e(text or p.get("card"))}</small></span><span class="p">{price(p)}</span></a>')


def pic(slug, src, text=None):
    p = product(slug)
    return (f'<a class="pic" href="/products/{e(slug)}/"><span class="ph"><img src="{e(src)}" alt="{e(p["name"])}" loading="lazy"></span>'
            f'<span class="nm">{e(p["name"])} <b>{price(p)}</b></span><span class="ln">{e(text or p.get("card"))}</span></a>')


def featured(posts):
    if not posts:
        return ''
    p = newest(posts)[0]
    imgs = p.get('imgs') or {}
    src = imgs.get('pinterest') or p.get('image') or ''
    head, tail = split_title(p['title'])
    stars = f'{p["rating"]} out of 5' if p.get('rating') else ''
    return (f'<a class="feat" href="/reading/{e(p["slug"])}/"><figure><img src="{e(src)}" alt="{e(imgs.get("alt"))}" loading="lazy" width="1000" height="1500"></figure>'
            f'<div class="ft"><p class="kick">My latest review{" · " + e(stars) if stars else ""}</p><h3>{e(head)}</h3>'
            + (f'<p class="tail">{e(tail)}</p>' if tail else '') + f'<p class="ex">{e(p.get("excerpt"))}</p><span class="tlink">Read the review</span></div></a>')


def reviews(posts, n, skip=0):
    posts = newest(posts)[skip:skip + n]
    out = []
    for p in posts:
        stars = f'{p["rating"]} out of 5' if p.get('rating') else ''
        title = p['title'].split(': ', 1)
        head, tail = (title[0], title[1]) if len(title) == 2 else (p['title'], '')
        out.append(f'<li><a href="/reading/{e(p["slug"])}/"><span class="t">{e(head)}</span><span class="s">{e(stars)}</span>'
                   + (f'<span class="d">{e(tail[:1].upper() + tail[1:])}</span>' if tail else '') + '</a></li>')
    return '\n        '.join(out)


def hello():
    desk = open(os.path.join(ROOT, 'src', 'desk-body.html'), encoding='utf-8').read()
    m = re.search(r'<svg class="wsvg"(.*?)</svg>', desk, re.S)
    return f'<svg class="hello"{m.group(1)}</svg>'.replace('aria-hidden="true"', 'role="img" aria-label="welcome to"', 1) if m else ''


def fill(src, posts):
    src = re.sub(r'<!--tile:([\w-]+)-->', lambda m: tile(m.group(1)), src)
    src = re.sub(r'<!--cover:([\w-]+)-->', lambda m: cover(m.group(1)), src)
    src = re.sub(r'<!--mini:([\w-]+)(?:\|([^>]*?))?-->', lambda m: mini(m.group(1), m.group(2)), src)
    src = re.sub(r'<!--row:([\w-]+)(?:\|([^>]*?))?-->', lambda m: row(m.group(1), m.group(2)), src)
    src = re.sub(r'<!--reviews:(\d+)(?::(\d+))?-->', lambda m: reviews(posts, int(m.group(1)), int(m.group(2) or 0)), src)
    src = re.sub(r'<!--book:([\w-]+)(?:\|([^>]*?))?-->', lambda m: book(m.group(1), m.group(2)), src)
    src = re.sub(r'<!--pic:([\w-]+):([^>|]+?)(?:\|([^>]*?))?-->', lambda m: pic(m.group(1), m.group(2), m.group(3)), src)
    src = re.sub(r'<!--price:([\w-]+)-->', lambda m: price(product(m.group(1))), src)
    src = src.replace('<!--featured-->', featured(posts), 1)
    src = re.sub(r'<!--bookimg:([\w-]+)(?:\|([^>]*?))?-->', lambda m: book_img(m.group(1), m.group(2) or ''), src)
    return src.replace('<!--hello-->', hello(), 1)
