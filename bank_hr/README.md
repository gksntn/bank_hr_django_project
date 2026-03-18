# FinansBank — İnsan Kaynakları & İş Başvuru Sistemi

Django ile geliştirilmiş tam kapsamlı banka İK ve iş başvuru yönetim sistemi.

---

## Özellikler

### Aday Tarafı
- Kayıt ol ve giriş yap
- Açık pozisyonları listele ve filtrele (departman, deneyim, tür)
- İş ilanı detaylarını görüntüle
- Online başvuru formu (CV yükleme, ön yazı, LinkedIn)
- Başvurularımı takip et (durum, mülakat tarihi)
- Başvuru geri çekme

### İK Uzmanı Tarafı
- İK Yönetim Paneli (istatistikler, son başvurular)
- Tüm başvuruları filtrele ve yönet
- Başvuru detayını incele, durum güncelle, puan ver
- İç not ekleme sistemi
- Mülakat tarihi atama
- İK uzmanı atama
- İş ilanı oluştur / düzenle / yayınla
- Raporlar ve analiz sayfası

---

## Kurulum (VS Code)

### 1. Projeyi klonla veya klasöre kopyala

```bash
cd bank_hr
```

### 2. Sanal ortam oluştur ve etkinleştir

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Bağımlılıkları yükle

```bash
pip install -r requirements.txt
```

### 4. Ortam değişkenlerini ayarla

```bash
copy .env.example .env        # Windows
cp .env.example .env          # macOS/Linux
```

`.env` dosyasını açıp `SECRET_KEY` değerini değiştirin.

### 5. Veritabanı migrasyonlarını çalıştır

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Örnek verileri yükle (isteğe bağlı ama önerilir)

```bash
python manage.py seed_data
```

Bu komut şunları oluşturur:
- 7 departman
- 6 aktif iş ilanı
- 3 kullanıcı hesabı (İK, Yönetici, Aday)

### 7. Süper kullanıcı oluştur (Django Admin için)

```bash
python manage.py createsuperuser
```

### 8. Geliştirme sunucusunu başlat

```bash
python manage.py runserver
```

Uygulama: **http://127.0.0.1:8000**
Admin Panel: **http://127.0.0.1:8000/admin**

---

## VS Code ile Debug

`F5` tuşuna basın veya **Run > Start Debugging** menüsünden başlatın.
`.vscode/launch.json` içinde hazır konfigürasyonlar bulunmaktadır.

---

## Test Kullanıcıları (seed_data sonrası)

| Rol         | Kullanıcı Adı | Şifre       |
|-------------|---------------|-------------|
| İK Uzmanı   | `hr_admin`    | `hr123456`  |
| Yönetici    | `manager`     | `manager123`|
| Test Aday   | `test_aday`   | `aday123456`|

---

## Proje Yapısı

```
bank_hr/
├── bank_hr/                  # Ana Django yapılandırması
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── apps/
│   ├── accounts/             # Kullanıcı yönetimi (özel User modeli)
│   ├── jobs/                 # İş ilanları ve departmanlar
│   ├── applications/         # Başvuru sistemi
│   └── hr_dashboard/         # İK paneli, raporlar, seed komutu
├── templates/
│   ├── base/                 # Ana şablon
│   ├── accounts/             # Giriş, kayıt, profil
│   ├── jobs/                 # İlan listesi ve detay
│   ├── applications/         # Başvuru formu ve listeleme
│   └── hr_dashboard/         # İK panel şablonları
├── static/                   # CSS, JS, görseller
├── media/                    # Yüklenen dosyalar (CV'ler)
├── .vscode/                  # VS Code yapılandırması
├── requirements.txt
├── manage.py
└── .env.example
```

---

## Kullanılan Teknolojiler

- **Python 3.10+** / **Django 4.2**
- **SQLite** (geliştirme) → PostgreSQL'e geçiş için `psycopg2-binary` hazır
- **Bootstrap 5.3** + **Bootstrap Icons**
- **django-crispy-forms** + **crispy-bootstrap5**
- **Pillow** (görsel işleme)
- **python-decouple** (.env yönetimi)

---

## Sonraki Adımlar (Geliştirme Önerileri)

- [ ] E-posta bildirimleri (başvuru alındı, durum değişti)
- [ ] PostgreSQL'e geçiş
- [ ] CV ayrıştırma (PDF okuma)
- [ ] Aday arama ve eşleştirme sistemi
- [ ] Mülakat takvim entegrasyonu
- [ ] REST API (DRF ile)
- [ ] Deployment: Gunicorn + Nginx + Docker
