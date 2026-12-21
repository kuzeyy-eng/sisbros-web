# Sis&Bros Cihangir web sitesi

sisbroscihangir.com sitesinin kaynak dosyaları. Site düz HTML/CSS/JS'dir, derleme gerekmez.

- `index.html`: tüm sayfa içeriği (menü, hakkımızda, galeri, ulaşım)
- `style.css`, `app.js`: görünüm ve dil/menü filtresi
- `assets/`: fotoğraflar ve logo
- `menus/`: menü PDF'leri ve görselleri

İlk sürüm 20.12.2026'da ChatGPT Sites'tan dışa aktarıldı.

## İngilizce sayfa
`en/index.html` elle düzenlenmez. `index.html`'de bir metni (ve `data-en` karşılığını) değiştirdikten sonra
`python3 tools/build_en.py` çalıştır, iki dosyayı birlikte yayınla.
