# Smart Home Automation & Energy Management System (Python CLI + GUI)

Simulasi keamanan dan hemat energi smart home memakai Aljabar Boolean. **Python 3 Standard Library only**, berjalan offline, tanpa perangkat keras.
Diuji pada Python 3.14 (juga berjalan pada 3.12).

Tersedia dua antarmuka di atas **satu** simulasi yang sama:

| Antarmuka | Berkas | Untuk |
|---|---|---|
| CLI (menu teks) | `main.py` | penggunaan cepat, cocok untuk terminal |
| GUI desktop | `gui.py` | presentasi akademik, penggunaan non-teknis |

## Instalasi
Tidak ada yang perlu diinstal. Pastikan `python --version` menunjukkan Python 3.9 atau lebih baru.
GUI memakai Tkinter yang sudah termasuk dalam instalasi Python standar (pada sebagian distro Linux:
`sudo apt install python3-tk`). Tidak ada koneksi internet, API, database, atau perangkat keras.

## Menjalankan
```text
python gui.py                                    # GUI desktop (Dashboard, Pengaturan, Logika)
python main.py                                   # program CLI
python -m unittest discover -s tests -v          # seluruh unit test (64 test)
python -c "import research; print(research.run_all())"   # mini research + tulis data/research_results.csv
python tools/generate_line_guide.py               # perbarui docs/LINE_BY_LINE_GUIDE.md setelah kode berubah
```

## GUI: tiga halaman

Navigasi tetap di sisi kiri (Dashboard / Pengaturan / Logika & Demonstrasi). Semua nilai berasal dari
`SmartHome` di `main.py`; GUI tidak menyimpan salinan state, dan setiap perubahan diproses
oleh modul asli lalu diikuti `refresh()`.

### 1. Dashboard
Ringkasan kondisi simulasi: kartu status keamanan, pencahayaan, jumlah perangkat aktif, dan konsumsi
energi hari simulasi (selalu diberi label **simulasi**). Di bawahnya: status tiap sensor yang benar-benar
ada di proyek, status sistem (SECURE / ALARM AKTIF / LAMPU ON-OFF / hemat energi aktif / NORMAL-WARNING),
dan daftar aktivitas terakhir berisi pesan perubahan otomatis dari `refresh()`.

### 2. Pengaturan
- **Sensor**: saklar pintu utama, pintu redundan, gerak, gerak online, occupied, dark.
- **Keamanan**: saklar mode keamanan + hasil evaluasi alarm dan alasannya.
- **Pencahayaan**: mode AUTO / ON / OFF (tiga keadaan kontrol, bukan Boolean) + status lampu.
- **Perangkat**: ON/OFF per perangkat. Perangkat Essential tidak bisa dimatikan; perangkat
  Conditional hanya mengikuti kondisinya; perangkat Non-essential melewati
  `request_turn_on` sehingga Strategy 1 & 2 tetap ditegakkan (penolakan ditampilkan dengan alasan).
- **Manajemen energi**: mode hemat energi, saklar Strategy 1 dan Strategy 2, majukan waktu simulasi
  (memakai `advance_minutes` + `refresh()` tiap menit), dan "Hari baru" (`reset_day`).
- **Reset simulasi**: membangun ulang `SmartHome` dari konfigurasi tersimpan.

### 3. Logika & Demonstrasi
- **Laboratorium operator**: enam operator (AND, OR, NOT, XOR, NAND, NOR) dengan input A/B (NOT hanya A).
  Hasil dihitung oleh `boolean_operations.evaluate_operator`, tabel kebenaran dari `truth_table`;
  baris yang cocok dengan input aktif ditandai.
- **Pemetaan logika smart home**: rumus yang benar-benar dipakai kode, dengan nilai input saat ini,
  hasil evaluasi, dan penjelasan. Setiap kartu diberi tag modul pemiliknya (mis. `security · AND · OR`).
- **Evaluasi live**: mengubah apa pun di Pengaturan langsung memperbarui nilai pada halaman ini dan
  dashboard, memperlihatkan alur `Input → Evaluasi Boolean → Keputusan sistem → Output aktuator`.

### Rumus Boolean yang dipetakan

| Aturan | Rumus | Modul |
|---|---|---|
| Alarm keamanan | `alarm_active = security_mode AND (door_open OR motion_detected)` | `security.py` |
| Lampu otomatis (mode AUTO) | `lamp_on = occupied AND dark` | `lighting.py` |
| Diagnostik sensor pintu | `door_mismatch = door_open XOR door_open_redundant` | `sensors.py` |
| Deteksi rumah sepi | `no_activity = NOR(door_open, motion_detected)` | `sensors.py` |
| Kelengkapan diagnostik | `diagnostics_incomplete = NAND(NOT door_mismatch, motion_sensor_online)` | `sensors.py` |
| Shutdown Non-essential (Strategy 1) | `nonessential_allowed = occupied AND NOT energy_saving_mode` | `energy_manager.py` |
| Batas penggunaan (Strategy 2) | `usage_blocked = duration_limit OR frequency_limit OR inactivity_exceeded` | `energy_manager.py` |
| Perangkat Conditional | `allowed = condition_met(condition, context)` (`lamp` / `occupied`) | `energy_manager.py` |

Catatan akademik: **AND, OR, NOT** dipakai langsung untuk keputusan aktuator. **XOR, NAND, NOR** dipakai
sebagai *diagnostik sensor* — ketiganya tidak memicu aktuator apa pun. Di halaman GUI perbedaan ini
ditulis eksplisit agar tidak menimbulkan klaim yang salah.

## Menu CLI
1 Sensor, 2 Security (alarm + diagnostik XOR/NOR/NAND), 3 Lighting (AUTO/ON/OFF), 4 Appliances,
5 Energy (Strategy 1 & 2, majukan waktu simulasi, laporan kWh, ubah batas), 6 Boolean demo (6 operator + tabel kebenaran),
7 Mini Research (3 eksperimen + CSV), 8 Exit. Input salah tidak menghentikan program; kosongkan input untuk membatalkan.

## Konfigurasi
Daya dan batas penggunaan ada di `config.py` (default) dan `data/config.json` (menimpa default). Semua angka adalah **asumsi simulasi**.

## Dokumentasi (urutan belajar yang disarankan)
1. `docs/BOOLEAN_LOGIC.md` — dasar logika dan rumus.
2. `docs/SRS.md` — kebutuhan, variabel, persamaan, dan keputusan atas ambiguitas.
3. `docs/SOFTWARE_ARCHITECTURE.md` — struktur dan diagram.
4. `docs/LINE_BY_LINE_GUIDE.md` — penjelasan setiap baris kode (dibuat otomatis dari kode).
5. `docs/TESTING_REPORT.md`, `docs/RESEARCH_METHODOLOGY.md`, `docs/JOURNAL_NOTES.md`.

## Catatan
Hasil energi adalah simulasi, bukan pengukuran listrik nyata. Referensi akademik pada jurnal belum diisi (ditandai `[PERLU REFERENSI]`).
