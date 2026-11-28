# Zirai Stok Bayii Yönetim Sistemi

Django ile geliştirilmiş, zirai ürün satan bayiler için temel stok ve satış yönetim uygulamasıdır.

## Özellikler

- Ürün ekleme, düzenleme ve arşivleme
- Kategori oluşturma
- Stok miktarı takibi
- Satış kaydı oluşturma
- Satış sırasında stok kontrolü
- Yetersiz stok kontrolü
- Günlük ciro ve brüt kâr bilgisi
- Kritik stok ürünlerini görüntüleme
- Ürün ve satış arama/listeleme
- Sayfalama
- Django yönetici paneli

## Kullanılan Teknolojiler

- Python
- Django
- SQLite (geliştirme ortamı için)
- HTML
- CSS
- JavaScript/Chart.js

## Kurulum

Projeyi bilgisayarınıza klonlayın:

```bash
git clone https://github.com/serhanaydul-del/stok-yonetim.git
cd stok-yonetim
```

Sanal ortam oluşturun:

```bash
python -m venv .venv
```

Sanal ortamı Windows'ta aktifleştirin:

```bash
.venv\Scripts\activate
```

Django'yu kurun:

```bash
python -m pip install django
```

Veritabanını oluşturun:

```bash
python manage.py migrate
```

Geliştirme sunucusunu başlatın:

```bash
python manage.py runserver
```

Uygulamayı tarayıcıda açın:

```text
http://127.0.0.1:8000/
```

## Yönetici Kullanıcısı Oluşturma

Django yönetim paneli için:

```bash
python manage.py createsuperuser
```

Yönetim paneli:

```text
http://127.0.0.1:8000/admin/
```

## Proje Yapısı

```text
config/                 Django proje ayarları
products/               Ürün, kategori ve satış uygulaması
products/models.py      Veritabanı modelleri
products/views.py       Sayfa işlemleri
products/forms.py       Formlar
products/templates/     HTML şablonları
products/static/        CSS dosyaları
manage.py               Django komut satırı aracı
```

## Notlar

- `.venv/` klasörü GitHub'a gönderilmez. Her geliştirici kendi sanal ortamını oluşturmalıdır.
- `db.sqlite3` dosyası GitHub'a gönderilmez. Ürün ve satış kayıtları yerel veritabanında tutulur.
- Gerçek kullanım öncesinde gizli ayarlar için `.env` dosyası ve PostgreSQL gibi bir üretim veritabanı kullanılmalıdır.

## Geliştiriciler

- Serhan Aydul

