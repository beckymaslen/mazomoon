"""Fill in the home page (src/home.html) from the product files, so names, prices and pictures match each product page.

Markers in src/home.html:
  <!--tile:slug-->    a product tile (picture, name, one line, price) linking to /products/slug/
  <!--cover:slug-->   a book cover with its name and one line, for the Create your own strip
  <!--mini:slug-->    a small row with a thumbnail, name and price
  <!--reviews:N-->    the newest N book reviews
  <!--hello-->        the handwritten "welcome" (the same strokes as the desk's welcome)
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = lambda t: html.escape(str(t or ''), quote=True)


def product(slug):
    path = os.path.join(ROOT, 'content', 'sales', slug + '.json')
    if not os.path.exists(path):
        raise SystemExit(f'src/home.html names {slug}, but content/sales/{slug}.json does not exist')
    return json.load(open(path, encoding='utf-8'))


def price(p):
    return f'£{float(p["price"]):.2f}' if p.get('price') else ''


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


def mini(slug):
    p = product(slug)
    img, alt = (p.get('hero') or ['', ''])[:2]
    return (f'<li><a href="/products/{e(slug)}/"><img src="{e(img)}" alt="" loading="lazy">'
            f'<span class="n">{e(p["name"])}<small>{e(p.get("card"))}</small></span><span class="p">{price(p)}</span></a></li>')


def reviews(posts, n):
    posts = sorted(posts, key=lambda p: p.get('date') or '', reverse=True)[:n]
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
    src = re.sub(r'<!--mini:([\w-]+)-->', lambda m: mini(m.group(1)), src)
    src = re.sub(r'<!--reviews:(\d+)-->', lambda m: reviews(posts, int(m.group(1))), src)
    return src.replace('<!--hello-->', hello(), 1)
