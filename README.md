# Bedrock Hardcore Reviver

<img src="icon.svg" width="96" alt="ikon">

Hidupkan lagi karakter yang sudah mati di dunia Minecraft Bedrock. Unggah `.mcworld` dapat `.mcworld`, unggah `.mctemplate` dapat `.mctemplate`. Semua diproses di browser, tidak ada yang dikirim ke server.

## Fitur
- Mendeteksi pemain yang mati atau masih hidup, lengkap dengan koordinat tempat mati dan level
- Pilih pemain mana yang mau dihidupkan
- Opsi pindah ke titik spawn, isi ulang lapar dan bersihkan efek, hapus resource dan behavior pack
- Opsi mematikan mode hardcore (hanya muncul di dunia hardcore)
- Bahasa Indonesia dan Inggris, dark mode, jalan offline
- Nama file hasil memuat tanggal, misalnya `My_World_revived_20261205.mctemplate`

Secara bawaan yang diubah hanya data pemain (status mati, waktu mati, darah). Perubahan ditulis sebagai satu file log baru di folder `db`, file dunia lainnya tidak disentuh. `level.dat` hanya diubah (satu byte penanda hardcore) kalau opsi mematikan hardcore dicentang. Simpan cadangan dunia aslinya.

## Mendapatkan halaman web
Halaman jadinya satu file `index.html` yang jalan offline (JSZip dan font sudah tertanam). Dua cara:

- Buka tab **Actions**, jalankan **Build APK**, lalu unduh artifact `bedrock-hardcore-reviver-web`.
- Atau bangun sendiri:
  ```
  npm install
  python3 scripts/build.py
  ```
  Hasilnya ada di `dist/index.html`. Kode sumbernya di `src/index.template.html`.

## APK
Folder `android/` berisi pembungkus WebView. Workflow **Build APK** menyusun halaman web, menyalinnya ke aset aplikasi, lalu membangun APK bernama `bedrock-hardcore-reviver-v{versi}.apk`.

1. Ubah `versionName` (dan `versionCode`) di `android/app/build.gradle` untuk versi baru.
2. Push ke `main`: APK muncul di Actions sebagai artifact.
3. Atau buat tag, misalnya `git tag v1.0.0 && git push origin v1.0.0`: APK dan `index.html` otomatis terlampir di halaman Releases.

APK ditandatangani dengan kunci debug, cukup untuk dipasang langsung di HP.

## Batasan
Dunia yang sangat besar (ratusan MB) bisa lambat atau gagal karena batas memori browser dan WebView. Halaman menampilkan peringatan untuk dunia di atas 200 MB.

## Lisensi
Lihat `LICENSE`. Komponen pihak ketiga ada di `THIRD_PARTY.md`.
