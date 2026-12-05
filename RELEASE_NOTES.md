# Bedrock Hardcore Reviver v1.0.0

Hidupkan lagi karakter yang sudah mati di dunia Minecraft Bedrock. Unggah `.mcworld` dapat `.mcworld`, unggah `.mctemplate` dapat `.mctemplate`. Semua diproses di perangkatmu, tidak ada file yang dikirim ke server.

## Yang baru di versi ini
- Mendeteksi pemain yang mati atau masih hidup, lengkap dengan koordinat tempat mati dan level
- Pilih pemain mana yang mau dihidupkan (mendukung dunia multiplayer)
- Opsi pindah ke titik spawn, isi ulang lapar dan bersihkan efek
- Opsi hapus resource pack dan behavior pack
- Opsi mematikan mode hardcore, hanya muncul di dunia hardcore
- Bahasa Indonesia dan Inggris, tampilan gelap, bisa dipakai tanpa internet
- Nama file hasil memuat tanggal, misalnya `My_World_revived_20261205.mcworld`

## File di rilis ini
- `bedrock-hardcore-reviver-v1.0.0.apk`: aplikasi Android
- `index.html`: halaman web satu file, buka langsung di browser

## Cara pakai
1. Buka aplikasi atau `index.html`.
2. Pilih file `.mcworld` atau `.mctemplate`.
3. Centang pemain yang mau dihidupkan, atur opsinya, lalu tekan **Hidupkan dan unduh**.
4. Impor file hasilnya ke Minecraft.

## Memasang APK
Android akan meminta izin memasang dari sumber tidak dikenal. APK ini ditandatangani dengan kunci debug, jadi izinkan pemasangan dari browser atau pengelola file yang kamu pakai. Hasil unduhan disimpan di folder Downloads.

## Yang diubah dan tidak diubah
Secara bawaan yang diubah hanya data pemain (status mati, waktu mati, darah). Perubahannya ditulis sebagai satu file log baru di folder `db`, jadi file dunia lainnya tidak disentuh. File `level.dat` dan daftar pack hanya diubah kalau opsinya kamu centang. File aslimu tidak ditimpa.

## Batasan
- Belum diuji di semua jenis dunia. Simpan cadangan dunia aslinya sebelum memakai hasilnya.
- Dunia yang sangat besar (ratusan MB) bisa lambat atau gagal karena batas memori browser dan WebView.
- Opsi pindah ke spawn butuh titik spawn yang valid di dunia. Kalau tidak ada, opsinya nonaktif.

## Lisensi
Lihat `LICENSE`. Komponen pihak ketiga (JSZip dan font Pixelify Sans) ada di `THIRD_PARTY.md`.

---

## English summary
Bring dead characters back to life in Minecraft Bedrock worlds. Upload a `.mcworld`, get a `.mcworld`. Upload a `.mctemplate`, get a `.mctemplate`. Everything runs on your device, nothing is uploaded.

**Features:** detects dead and alive players with death coordinates, per-player selection, optional move to spawn, refill hunger and clear effects, remove packs, turn off hardcore mode, Indonesian and English UI, works offline.

**Files:** `bedrock-hardcore-reviver-v1.0.0.apk` (Android) and `index.html` (single-file web page).

**Notes:** by default only player data changes, written as a new log file in `db`. `level.dat` and pack lists change only if you tick those options. The APK is debug-signed, so allow installs from unknown sources. Keep a backup of your original world, and very large worlds may fail on mobile.
