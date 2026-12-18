# Panduan: mematikan b-masryef.luncur.in dan Worker-nya

Panduan ini untuk mematikan alamat lama **b-masryef.luncur.in** beserta Worker Cloudflare-nya, **`masryef-web-2026-b`**, tanpa mengganggu situs utama **masryef.luncur.in** (Worker **`masryef-web-2026`**). Item terkait di daftar terbuka: C9 di [OPEN-ITEMS](OPEN-ITEMS.md).

Waktu: sekitar 15 menit. Yang dibutuhkan: login ke dashboard Cloudflare (akun yang memegang domain `luncur.in`) dan akses ke repo GitHub.

## Sebelum mulai: kenali dua Worker-nya

Namanya mirip, jadi ini yang paling penting:

| Worker | Alamat | Nasib |
|---|---|---|
| `masryef-web-2026-b` (ada **-b** di ujung) | b-masryef.luncur.in | **Dimatikan** |
| `masryef-web-2026` (tanpa -b) | masryef.luncur.in | **Jangan disentuh** |

Setiap kali mau klik tombol hapus atau disconnect, cek dulu nama Worker di bagian atas halaman: harus ada **-b** di ujungnya.

Yang perlu tahu juga:

- Situs utama berjalan di Worker sendiri dengan domain sendiri. Menghapus Worker `-b` tidak mengubah apa pun di masryef.luncur.in.
- b-masryef tidak pernah diberikan ke klien, jadi tidak perlu dialihkan (redirect) ke masryef. Kalau suatu saat ternyata perlu, lihat "Alternatif" di bagian bawah.
- **Urutan langkah penting.** Build otomatis Worker `-b` menjalankan `wrangler deploy --env b`, dan konfigurasi `env b` di `wrangler.jsonc` berisi domain b-masryef. Selama build itu masih nyala, setiap merge ke `main` bisa memasang kembali domainnya. Jadi build dimatikan dulu (langkah 1), domain dilepas, Worker dihapus, lalu kodenya dibersihkan (langkah 6).

## Langkah 0. Pastikan situs utama sehat (1 menit)

1. Buka https://masryef.luncur.in di browser. Halaman harus tampil normal.
2. Catat isinya untuk perbandingan nanti, misalnya ada tulisan "13+" countries dan tidak ada MDEC.

Kalau masryef.luncur.in sendiri bermasalah, berhenti di sini dan bereskan itu dulu.

## Langkah 1. Matikan build otomatis Worker -b

1. Buka https://dash.cloudflare.com dan pilih akun yang berisi `luncur.in`.
2. Di menu kiri, buka **Compute (Workers)**, lalu **Workers & Pages**. (Di beberapa tampilan menu ini langsung bernama **Workers & Pages**.)
3. Klik **`masryef-web-2026-b`**. Cek namanya: ada **-b**.
4. Buka tab **Settings**, lalu bagian **Build**.
5. Di baris **Git repository** (`yasir-mukhtar/masryef-web-2026`), klik **Disconnect**, lalu konfirmasi.

✅ Cek: bagian Build sekarang menawarkan **Connect** lagi, bukan menampilkan repo. Di tab **Deployments** tidak ada build baru yang berjalan.

## Langkah 2. Lepas domain b-masryef.luncur.in dari Worker -b

Masih di Worker `masryef-web-2026-b`:

1. Tab **Settings**, bagian **Domains & Routes**.
2. Di baris **b-masryef.luncur.in** (jenis *Custom domain*), klik tombol tiga titik atau **⋯**, lalu **Remove** / **Delete**, dan konfirmasi.
3. Kalau di daftar itu juga ada baris `*.workers.dev`, biarkan dulu. Itu ikut hilang di langkah 4.

Domain dilepas dulu secara terpisah (bukan langsung hapus Worker) supaya kita bisa memastikan DNS-nya benar-benar bersih di langkah 3.

✅ Cek: di **Domains & Routes** tidak ada lagi b-masryef.luncur.in.

## Langkah 3. Cek DNS domain luncur.in

1. Kembali ke beranda akun, klik domain **luncur.in**.
2. Buka **DNS**, lalu **Records**.
3. Di kotak pencarian, ketik `b-masryef`.
   - **Tidak ada hasil:** bagus, lanjut.
   - **Masih ada record `b-masryef`** (biasanya jenis *Worker* atau *AAAA* dengan keterangan Worker): klik **Edit**, lalu **Delete**. Hapus **hanya** record yang namanya persis `b-masryef`.
4. Ketik `masryef` di kotak pencarian. Record **`masryef`** (tanpa b-) harus masih ada. **Jangan diubah.**

✅ Cek: tidak ada record `b-masryef`; record `masryef` masih utuh.

## Langkah 4. Hapus Worker masryef-web-2026-b

1. Buka lagi **Workers & Pages**, klik **`masryef-web-2026-b`**. Cek namanya sekali lagi: ada **-b**.
2. Tab **Settings**, gulir ke paling bawah, klik **Delete** (bagian *Delete Worker*).
3. Cloudflare meminta mengetik nama Worker. Ketik `masryef-web-2026-b`, lalu konfirmasi.

✅ Cek: di daftar **Workers & Pages** tinggal `masryef-web-2026` (tanpa -b).

## Langkah 5. (Opsional) Bersihkan sertifikat

Cloudflare kadang menyisakan sertifikat untuk domain yang sudah dilepas. Tidak berbahaya, hanya kerapian.

1. Domain **luncur.in**, lalu **SSL/TLS**, lalu **Edge Certificates**.
2. Kalau ada sertifikat yang **hanya** berisi `b-masryef.luncur.in`, hapus. Jangan hapus sertifikat yang juga mencakup `masryef.luncur.in`, `luncur.in` atau `*.luncur.in`. Kalau ragu, biarkan saja.

## Langkah 6. Bersihkan kodenya di repo

Sisa b-masryef di kode: blok `env.b` di `wrangler.jsonc`, `--env b` di skrip `package.json`, dan bagian README yang menyebut dua Worker. Perubahannya sudah siap di [PR #13](https://github.com/yasir-mukhtar/masryef-web-2026/pull/13) (masih draft).

Satu hal yang perlu disesuaikan dulu: README di PR #13 menulis bahwa b-masryef "meneruskan" (forward) ke masryef.luncur.in. Karena kita mematikannya, bukan meneruskan, kalimat itu perlu diganti menjadi "sudah dimatikan pada (tanggal)". **Cukup minta Claude:** "b-masryef sudah saya matikan, rapikan PR #13 lalu merge." Claude akan mengubah kalimat itu, menandai C9 selesai di OPEN-ITEMS, lalu merge.

Kalau mau sendiri: perbaiki kalimat README itu di PR #13, klik **Ready for review**, lalu **Merge**.

Merge ini hanya boleh setelah langkah 1. Kalau build Worker -b masih tersambung, build-nya akan gagal karena `env b` sudah tidak ada (tidak merusak apa pun, hanya muncul build gagal).

✅ Cek: setelah merge, Worker `masryef-web-2026` membangun `main` seperti biasa (tab **Deployments** hijau) dan masryef.luncur.in tetap tampil normal.

## Langkah 7. Verifikasi akhir

Beri jeda 5–10 menit (DNS dan cache perlu waktu), lalu:

| Cek | Hasil yang benar |
|---|---|
| Buka https://b-masryef.luncur.in (sebaiknya di jendela incognito) | Tidak terbuka: error seperti "This site can't be reached" / `DNS_PROBE_FINISHED_NXDOMAIN`, atau halaman error Cloudflare. **Bukan** situs Masryef. |
| Buka https://masryef.luncur.in dan beberapa halaman (About, Expertise, Insights) | Tampil normal, sama seperti di langkah 0 |
| Cloudflare, Workers & Pages | Hanya `masryef-web-2026` |
| Cloudflare, luncur.in, DNS | Tidak ada `b-masryef`; `masryef` masih ada |
| PR berikutnya di GitHub | Masih dapat link preview dari Cloudflare seperti biasa |

Dari terminal (opsional): `nslookup b-masryef.luncur.in` harus menjawab tidak ditemukan (NXDOMAIN), sementara `nslookup masryef.luncur.in` tetap menjawab alamat.

Kalau b-masryef masih menampilkan situs setelah 30 menit: cek lagi langkah 2 dan 3 (biasanya record DNS yang tertinggal), lalu coba dari jaringan lain atau HP dengan data seluler untuk menyingkirkan cache browser.

## Kalau ada yang salah: cara mengembalikan (rollback)

**Situs utama masryef.luncur.in ikut mati?** Hampir pasti yang terhapus atau terlepas adalah milik Worker tanpa -b. Buka **Workers & Pages**, lalu `masryef-web-2026`, lalu **Settings**, lalu **Domains & Routes**, lalu **Add**, lalu **Custom domain**, isi `masryef.luncur.in`, simpan. Cloudflare membuat DNS dan sertifikatnya sendiri dalam beberapa menit. Kalau Worker-nya sendiri terhapus, minta Claude membantu memasangnya kembali dari repo (`npx wrangler deploy`), lalu pasang domainnya seperti tadi dan sambungkan lagi build-nya (Settings, Build, Connect, repo `yasir-mukhtar/masryef-web-2026`, branch `main`).

**Ternyata b-masryef masih dibutuhkan:**

- *Sebelum langkah 4 (Worker belum dihapus):* Settings, Domains & Routes, Add, Custom domain, isi `b-masryef.luncur.in`. Untuk build otomatis: Settings, Build, Connect, pilih repo, branch `main`, deploy command `npx wrangler deploy --env b`.
- *Setelah Worker dihapus, PR #13 belum di-merge:* dari komputer yang sudah login Cloudflare (`npx wrangler login`), di folder repo pada `main`, jalankan `npm install` lalu `npm run deploy`. Perintah itu membuat ulang Worker `masryef-web-2026-b` sekaligus memasang domain b-masryef.luncur.in.
- *Setelah PR #13 di-merge:* sama seperti di atas, tetapi dari commit sebelum merge PR #13 (`git checkout <commit sebelum merge>`, lalu `npm install` dan `npm run deploy`). Atau minta Claude yang menyiapkannya.

## Alternatif: dialihkan, bukan dimatikan

Kalau suatu hari ternyata ada orang yang masih memegang link b-masryef, alamat itu bisa dibuat meneruskan pengunjung ke masryef.luncur.in alih-alih mati. Caranya ada di [HANDOVER.md](../HANDOVER.md), bagian 4.1, langkah A (Redirect Rule di domain luncur.in). Untuk redirect, Worker -b dan domainnya harus tetap ada; jadi pilih salah satu: dimatikan (panduan ini) atau dialihkan.
