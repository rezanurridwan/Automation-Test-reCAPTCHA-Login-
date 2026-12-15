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
