"""index.html'den İngilizce sayfayı (en/index.html) üretir.

Kullanım: python3 tools/build_en.py
index.html'deki her metnin data-en karşılığını kullanır. index.html'de
bir metni değiştirdikten sonra bu komutu çalıştırıp ikisini birlikte yayınla.
"""
import html, json, re, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / "index.html").read_text(encoding="utf-8")
out = src

# 1) Görünen metinler: data-tr/data-en taşıyan yaprak öğelerin içi -> data-en
leaf = re.compile(r'(<(\w+)\b[^>]*?\bdata-tr="[^"]*" data-en="([^"]*)"[^>]*>)(.*?)(</\2>)', re.S)
out = leaf.sub(lambda m: m.group(1) + m.group(3) + m.group(5), out)

# 2) alt / aria-label / title öznitelikleri
def swap_attr(text, attr, key):
    tag = re.compile(r'<[^>]*\bdata-%s-en="([^"]*)"[^>]*>' % key)
    def fix(m):
        t = m.group(0)
        return re.sub(r'(\s%s=")[^"]*(")' % attr, lambda a: a.group(1) + m.group(1) + a.group(2), t, count=1)
    return tag.sub(fix, text)
out = swap_attr(out, "alt", "alt")
out = swap_attr(out, "aria-label", "label")
out = swap_attr(out, "title", "title")

# 3) <head>
EN_TITLE = "Sis&amp;Bros Cihangir | Dog-friendly Café &amp; Breakfast in Cihangir, Istanbul"
EN_DESC = ("Turkish breakfast, specialty coffee and vegan options in Cihangir, Beyoğlu. "
           "A dog- and cat-friendly café, open daily 08:00–20:30. Menu with prices and directions.")
out = out.replace('<html lang="tr">', '<html lang="en">', 1)
out = re.sub(r'<title>.*?</title>', '<title>%s</title>' % EN_TITLE, out, count=1)
out = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % EN_DESC, out, count=1)
out = out.replace('<link rel="canonical" href="https://sisbroscihangir.com/">', '<link rel="canonical" href="https://sisbroscihangir.com/en/">', 1)
out = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % EN_TITLE, out, count=1)
out = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % EN_DESC, out, count=1)
out = out.replace('<meta property="og:url" content="https://sisbroscihangir.com/">', '<meta property="og:url" content="https://sisbroscihangir.com/en/">', 1)
out = out.replace('<meta property="og:locale" content="tr_TR">', '<meta property="og:locale" content="en_GB">', 1)
out = out.replace('<meta property="og:locale:alternate" content="en_GB">', '<meta property="og:locale:alternate" content="tr_TR">', 1)
out = re.sub(r'<meta name="claude:search"[^>]*>\n', '', out)

# 4) Dil düğmesi: Türkçe sayfaya bağlantı
out = re.sub(r'<a id="language"[^>]*>EN</a>',
             '<a id="language" href="/" hreflang="tr" lang="tr" aria-label="Türkçe sayfaya geç">TR</a>', out, count=1)

# 5) Göreli yollar bir üst klasöre
out = re.sub(r'(\s(?:src|href|poster)=")(?!https?:|/|#|mailto:|tel:)', r'\1../', out)
out = re.sub(r'(srcset=")([^"]*)', lambda m: m.group(1) + re.sub(r'(^|,\s*)(?!https?:|/)', r'\1../', m.group(2)), out)
out = out.replace('<span id="open-status">Her gün 08.00–20.30</span>', '<span id="open-status">Open daily 08:00–20:30</span>')

# 6) SSS şeması İngilizce
qa = re.findall(r'<summary[^>]*>(.*?)</summary><p[^>]*>(.*?)</p>', out, re.S)
faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}} for q, a in qa]}
out = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',
             lambda m: '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + '</script>', out, count=1, flags=re.S)

# Not: işletme şeması (@id #cafe) Türkçe sayfadakiyle aynı kalır.
(root / "en").mkdir(exist_ok=True)
(root / "en" / "index.html").write_text(out.replace("<html lang=\"en\">", "<!-- Bu dosya tools/build_en.py ile üretilir; elle düzenleme. -->\n<html lang=\"en\">", 1), encoding="utf-8")
print("en/index.html yazıldı:", len(out), "bayt,", len(qa), "SSS")
