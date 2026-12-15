# Automation Test reCAPTCHA Login

Test otomatis (Playwright + Python + pytest) untuk memverifikasi proteksi
Google reCAPTCHA v3 pada form login `app.mekar-test.xyz` (email dan password saja).

## Skenario

| No | Skenario | Ekspektasi | Scope |
|----|----------|------------|-------|
| 1 | Login via automation tanpa token valid | HTTP 4xx dengan pesan reCAPTCHA, user tetap di halaman login | FE (UI) dan BE (API) |
| 2 | Login dengan token reCAPTCHA di header `x-recaptcha-token` | HTTP 2xx, user pindah ke `/notification` | FE dan BE |
| 3 | Login dengan ID bypass di header `x-recaptcha-token` | HTTP 2xx, user pindah ke `/notification` | FE dan BE |

Skenario BE untuk nomor 1 diuji dengan tiga kondisi: tanpa header, header kosong,
dan token palsu.

## Struktur

```text
config/settings.py       baca konfigurasi dari .env
pages/login_page.py      page object form login
utils/assertions.py      assertion status dan pesan reCAPTCHA
utils/masking.py         masking password, token, ID bypass
utils/report.py          pembuat laporan PDF
tests/fe/                test lewat UI
tests/be/                test lewat API
conftest.py              fixture bersama
```

## Setup

Butuh Python 3.10 atau lebih baru.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
cp .env.example .env             # Windows: copy .env.example .env
```

Isi `.env`:

| Variabel | Isi |
|----------|-----|
| `BASE_URL` | URL aplikasi |
| `AUTH_URL` | Endpoint login |
| `LOGIN_PATH` | Path halaman login (`/`) |
| `SUCCESS_PATH` | Path setelah login berhasil (`/notification`) |
| `APP_EMAIL`, `APP_PASSWORD` | Akun test |
| `RECAPTCHA_BYPASS_ID` | ID bypass dari soal |
| `RECAPTCHA_TOKEN` | Opsional, token untuk skenario 2 (lihat bawah) |

File `.env` tidak ikut di-commit.

## Menjalankan

```bash
pytest                     # semua test
pytest tests/fe            # UI saja
pytest tests/be            # API saja
pytest -k bypass           # skenario 3
pytest -k recaptcha_token  # skenario 2