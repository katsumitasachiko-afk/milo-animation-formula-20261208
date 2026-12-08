# Riset — Scene-Locked: The Milo Animation Formula

Tanggal riset: 8 Desember 2026. Slug: `u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`.

Dokumen ini adalah hasil run RISET. Seluruh penulisan kerja berada di `/home/hatch/workspace/makefun/milo-animation-formula-20261208-work`. Angka dan status kompetisi di bawah merujuk snapshot koordinator, bukan klaim bahwa leaderboard sudah diperbarui secara langsung. Analisis menjalankan urutan **RISET → PELAJARI RANK → PELAJARI RULES → PELAJARI MAKEFUN** sebelum implementasi entri.

## Requirements

### Sumber yang dibaca dan cara memeriksanya

Keenam sumber koordinator dibaca:

| Sumber | Isi yang digunakan |
| --- | --- |
| [comp-milo.json](../batch-20261208-1300/comp-milo.json) | Description, seluruh 627 metadata submission, rules lengkap, resolution, harness, limits, hadiah, fase, dan blind rounds. JSON diparse seluruhnya; semua judul, handle, waktu, dan status dicocokkan dengan daftar judul. |
| [req-milo.json](../batch-20261208-1300/req-milo.json) | Deliverables, seluruh 57 checks beserta applicability dan threshold, quota, deadlines, escrow, `how_to_submit`, README exact, dan jadwal ronde. String panjang dibaca dalam bentuk JSON terurai agar tidak berhenti pada pemotongan tampilan 2.000 karakter per baris. |
| [milo-resolution.txt](../batch-20261208-1300/milo-resolution.txt) | Resolution lengkap, persona juri lengkap, ranking, tie-break, contender, transcript, dan verifikasi. |
| [milo-key-checks.txt](../batch-20261208-1300/milo-key-checks.txt) | Penjelasan checks kunci dan `how_to_submit`; dicocokkan dengan requirements utama. |
| [rival-titles-milo.txt](../batch-20261208-1300/rival-titles-milo.txt) | **Seluruh 627 baris**, bukan sampel 200; contoh pada dokumen memakai nomor baris berkas ini. |
| [lb-milo.json](../batch-20261208-1300/lb-milo.json) | `entries: []`, `metrics_withheld: true`, `scores_visible: false`, `submission_rule: Force_Last`. |

Alat analisis lokal [audit_research.py](audit_research.py) memeriksa kesesuaian 627 baris dengan JSON, menghitung pola judul, serta memvalidasi draft dan kutipan dokumen. Ini alat riset; bukan entrypoint bounty. Perintah reproduksi analisis: `python3 audit_research.py`; klasifikasi lengkap: `python3 audit_research.py --classifications`; audit dokumen: `python3 audit_research.py --document`.

### Apa yang sebenarnya diminta

Entri adalah **FORMULA produksi video animasi AI** untuk **Milo the Orange Cat and the Rain Lantern**. Formula harus membawa empat unsur dalam teks yang sama: prompt template yang dapat dipakai ulang, workflow berurutan, tool chain beserta settings konkret, dan penerapannya scene-by-scene dari jalan pertama yang diguyur hujan sampai cahaya lentera. Desain/proposi Milo, sound design, dan look harus bertahan antar-shot. Formula paling bisa dijalankan oleh orang lain menjadi sasaran penilaian.

Artefak yang dibandingkan juri adalah teks `/output/entry.txt`. Tidak ada deliverable video, render, bobot model, audio, maupun screenshot yang diwajibkan pada bounty ini. Tool animasi yang disebut formula adalah petunjuk bagi studio yang kelak menggunakannya; program entri hanya menghasilkan teks formula dalam sandbox tanpa network.

Paket sumber tidak menyertakan naskah cerita lengkap, aset karakter resmi, atau storyboard kanonis: `harness.input_data` dan dataset fase bernilai null, dan resolution menyebut sponsor tidak mengunggah code/data. Karena itu, jalan hujan → penemuan/interaksi lentera → glow adalah cakupan yang benar-benar diketahui. Aksi menekan sakelar, bentuk lentera, aksesori Milo, dan lima shot dalam draft adalah keputusan kreatif orisinal, **bukan detail cerita kanonis yang diklaim berasal dari sponsor**. Tidak ada aturan 30 scene; angka `30` dalam slug adalah bagian handle sponsor `keen-pika-30`.

| Hal | Persyaratan/angka yang ditemukan |
| --- | --- |
| Harness | `program/v1`; root `main.py` untuk Python 3.13 atau `main.ts` untuk Node 22. |
| Artefak | Satu teks UTF-8, 1–1.000 karakter, tidak hanya whitespace, di `$MAKEFUN_OUTPUT_DIR/entry.txt`; nilai lingkungan grader adalah `/output`. |
| Jalannya program | Deterministik, exit 0, tanpa network; semua kode yang dieksekusi harus ada pada submitted commit. |
| Batas run | 60 detik wall time per run, 1 CPU, 512 MB RAM tanpa swap, 64 proses, `/tmp` tmpfs 256 MB; diperiksa melalui dua eksekusi. |
| Batas ukuran repo | **Tidak ada angka cap tree repo yang dipublikasikan pada snapshot ini**: `entry_size.applies=false`, threshold null, dan `bundle.harness` tidak memiliki `max_entry_bytes`. Jangan memindahkan cap 1 MiB milik bounty lain ke sini. |
| Batas unggahan source bundle | 536.870.912 byte / 512 MiB untuk transport git bundle alternatif; ini berbeda dari cap tree repo dan berbeda pula dari transcript bundle. |
| Awal window | `2026-12-08T05:23:27Z` = 12:23:27 WIB, 8 Desember 2026. Repo GitHub harus dibuat setelah waktu ini. |
| Tutup entri | **`2026-12-09T05:25:00Z` = 12:25 WIB, 9 Desember 2026.** |
| Hadiah | Total $2 USDC: juara 1 $0,91; juara 2 $0,64; juara 3 $0,45. Tidak ada entry fee. |

## Pola Rival

### Pelajari rank: hasil yang tersedia dan batas kesimpulan

Leaderboard publik dalam `lb-milo.json` memiliki **0 baris**, bukan 0 pesaing. `comp-milo.json` memuat **627 submission dari 622 handle unik**, terdiri dari 624 `passed`, 2 `verifying`, dan 1 `pending`. `blindRounds.judged=0`, ketiga elemen `ranked` null, dan board hidden. Submission terakhir dalam daftar bertimestamp `2026-12-08T05:58:21.341Z`; angka 627 adalah jumlah dalam snapshot itu, bukan jaminan jumlah saat deadline.

**Tidak ada peringkat rival atau pemenang yang dapat dipelajari dari snapshot ini. Isi `entry.txt` rival tidak terlihat pada akses/data publik yang tersedia untuk riset ini.** Semua 627 objek submission memiliki `sourceWithheld:true` dan `link:""`; berkas judul berisi nama publik entri, bukan isi formula. Dengan demikian tidak ada dasar untuk menyebut suatu rival “formula terbaik”, mengklaim sudah membaca formulanya, atau mengaitkan frasa judul dengan win rate. Status `passed` juga bukan ukuran kualitas formula di mata juri.

Ada ketidaksesuaian visibilitas yang perlu dicatat jujur: teks aturan umum Feed menyatakan artefak dapat ditampilkan setelah grade development direkam, termasuk ketika blind rounds aktif. Namun keenam berkas yang tersedia tidak memuat satu pun artefak rival atau tautan sumber yang dapat dibaca. Riset ini tidak menganggap wording Feed sebagai bukti bahwa isi rival telah diamati. Kesimpulan strategi di bawah terbatas pada **sinyal judul**, tanpa skor maupun formula rival.

### Hitungan klasifikasi semua 627 judul

| Kategori judul, saling lepas | Jumlah | % dari 627 | Makna penghitungan |
| --- | ---: | ---: | --- |
| Nama kompetisi persis, byte-for-byte | **195** | 31,10% | Tepat `Scene-Locked: The Milo Animation Formula`. |
| Pengulangan nama kompetisi dengan perubahan kosmetik | **5** | 0,80% | Baris 1, 131, 554, 589, 602: tambahan handle/entry/v1, kapitalisasi, atau tanda baca/penyambungan kata. |
| Nama topik generik/variasi Milo tanpa sudut produksi tertentu | **158** | 25,20% | Variasi nama cerita/formula/scene-lock, termasuk judul seperti “How to Make Milo”, tanpa metode atau spesifikasi tertentu. |
| Bentuk nama otomatis dua kata + kode | **115** | 18,34% | Bentuk `Adjective Noun ABC12`; cocok dengan pola nama yang platform jelaskan ketika submit tanpa title. Bentuk judul ini saja tidak membuktikan bagaimana entri dibuat atau kualitasnya. |
| Penekanan spesifik: metode, detail teknis, durasi, estetika, atau framing cerita | **152** | 24,24% | Menyebut antara lain template/lock block, seed, sound, settings, QC, jumlah shot, warna, atau gagasan cerita tertentu. Ini klasifikasi judul, bukan bukti implementasi. |
| Judul lain yang tidak cukup informatif | **2** | 0,32% | Baris 306 `v1`; baris 606 `Carbon entry — u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`. |
| **Total** | **627** | **100,00%** | Seluruh baris dibaca dan dihitung. |

Jadi jawaban ketat untuk “meniru mentah-mentah” adalah **195**; jika variasi kosmetik disertakan, **200** atau 31,90%. Kelompok nama kompetisi + variasi topik generik berjumlah **358** atau 57,10%. Sebanyak **152** judul menonjolkan sudut tertentu. Sisa judul otomatis/opaque tidak dipaksa menjadi kategori formula generik atau formula berkualitas rendah.

Metode replikasi: perbandingan literal mendahului lima indeks kosmetik; nama otomatis cocok regex `[A-Z][a-z]+ [A-Z][a-z]+ [A-Z0-9]{5}`. Untuk generik, judul di-lowercase, `SceneLocked` dipisah menjadi `scene locked`, kemudian token huruf/angka dibandingkan dengan kosakata tertutup nama topik yang tercantum dalam alat analisis. Dua indeks opaque dipisahkan; sisanya dibaca sebagai penekanan spesifik/editorial. Kategori terakhir mencakup estetika/cerita seperti `Amber Lantern`, sehingga tidak boleh dilaporkan sebagai “152 workflow teknis”. Angka literal 195 tidak bergantung pada penilaian kategori editorial ini.

### Kata dan frasa yang paling sering muncul

Token dihitung case-insensitive dengan regex `[a-z]+|[0-9]+`, tanda baca/penghubung memisah kata, dan `SceneLocked` dinormalisasi. Kolom “kemunculan” menghitung pengulangan dalam judul yang sama; kolom “judul” menghitung maksimal sekali per submission. Handle/timestamp/status tidak dihitung. Tabel mengutamakan kata bermakna, mengabaikan stopword dan pecahan angka kode otomatis.

| Kata | Kemunculan | Jumlah judul yang memuat |
| --- | ---: | ---: |
| milo | 510 | 498 |
| formula | 445 | 442 |
| scene | 398 | 385 |
| locked | 375 | 370 |
| animation | 328 | 328 |
| lock | 92 | 84 |
| lantern | 73 | 72 |
| rain | 64 | 64 |
| sound | 42 | 42 |
| cat | 42 | 42 |
| one | 41 | 26 |
| scenes | 39 | 39 |
| character | 29 | 29 |
| workflow | 21 | 21 |
| template | 21 | 21 |
| prompt / seed / verbatim | masing-masing 18 | masing-masing 18 |
| hum | 15 | 15 |
| locks | 14 | 14 |

Frasa/tema berikut dihitung berdasarkan **jumlah judul**, saling tumpang tindih, tanpa menjumlahkannya sebagai kelompok terpisah: `scene-locked`/`scene locked` 358; `milo animation formula` 298; `rain lantern`/`rain-lantern` 41; `prompt template` 10; `5/five scene(s)` 24; `6/six scene(s)/shots` 9; `4/four scene(s)` 5; `3/three scene(s)` 4; `30-scene(s)` 2. Judul dengan kata Runway 4, Kling 6, QC 4. Bentuk `5 Locked Scenes` tidak cocok regex sederhana `5/five[- ]scene(s)`, sehingga 24 adalah hitungan frasa eksplisit itu, bukan semua rujukan semantis ke lima scene. Kecocokan `30-scene` di dalam slug pada baris 606 sengaja tidak dihitung sebagai klaim jumlah scene.

Judul literal berulang terbanyak: nama kompetisi 195 kali; `Milo Animation Formula` 29; `Milo Scene-Lock Formula` 9; `Scene-Locked Milo Animation Formula` 9; `Milo Animation Formula — Scene-Locked` 9; `Scene-Locked Milo Formula` 8; `The Milo Animation Formula` 6.

### Contoh judul rival ASLI yang dibaca

Semua kutipan berikut adalah **judul publik persis**, bukan ekstrak `entry.txt`. Nomor adalah baris dalam `rival-titles-milo.txt`.

| Baris | Handle | Judul publik asli | Sinyal yang tampak dari judul |
| ---: | --- | --- | --- |
| 2 | batu | Scene-Locked: The Milo Animation Formula | Salinan nama kompetisi; 195 judul sama persis. |
| 1 | isekai | Scene-Locked: The Milo Animation Formula · isekai | Variasi kosmetik. |
| 9 | lialie | Milo Animation Formula | Nama topik generik; judul persis ini 29 kali. |
| 4 | lively-gecko-77-9221 | Cogent Palette S027N | Bentuk nama otomatis; tidak mengungkap metode. |
| 6 | spoetra13 | MILO LOCK: Paste Every Shot | Mengiklankan pengulangan lock antar-shot. |
| 29 | kece-studio | Scene-Locked Milo: Seed 7701, Four Scenes, No Drift | Seed dan empat scene diklaim pada judul. |
| 47 | amelia-shofie | Paste the Lock, Start on the Last Frame | Sinyal frame chaining. |
| 75 | tenacious-pap | Milo Formula: Storyboard Continuity Log | Log kontinuitas. |
| 88 | lunch-rush | Scene-locked Milo formula: verbatim character+sound locks, 5 scenes, Runway/Kling settings — 984 chars | Sudah mengiklankan banyak unsur rubric dan batas panjang. |
| 138 | kerjaan-miku | CHARACTER LOCK: Milo, small orange tabby, amber eyes, cream belly, faded red scarf, 3/4 view, eye level. Rain lantern, seed 42, Runway Gen-4. | Judul berisi detail desain; tetap tidak mengungkap formula penuh. |
| 148 | alokff354 | Milo Formula: Director's QC Gates | Kontrol mutu. |
| 159 | alvinhpb-svg | Milo One-Shot Lock: 12-Second Animation Formula | Pendekatan satu take dan durasi. |
| 193 | terr-ne | The Milo Lock Formula — 31 locked settings, 3/3 scenes, seed 424242, 939 chars | Banyak angka dan klaim panjang; tidak terverifikasi dari artefak. |
| 205 | nana892 | Milo Formula: Sound-First Lock | Suara sebagai sudut utama. |
| 247 | nhutcuongg186 | MILO COLOUR BIBLE — rerun from numbers, not memory. | Bible warna dan parameter angka. |
| 276 | tora168 | 5-scene Milo formula: verbatim cat lock, 120Hz lantern hum, seed-4217 Kling workflow, teal/amber grade — 978 chars | Audio numerik dan colour grade. |
| 333 | rappi | 5 scenes, 1 locked cat, 3 sound layers: Milo formula - seed 42, 24fps 1080p, Runway Gen-4 + Topaz + Resolve, rain -18dB, lantern hum 120Hz | Banyak spesifikasi teknis sudah digunakan dalam judul pesaing. |
| 372 | tidy-panda-88 | Milo and the Rain Lantern: locked CAT/LAMP prompts, LoRA+IP-Adapter+Kling workflow, one sound bed, six scenes | Lock prop, identity conditioning, audio bed, enam scene. |
| 384 | puan | Milo Animation Formula: lantern-first, rewind to the rain | Framing cerita nonlinier. |
| 469 | saurus | Milo animation formula: verbatim character lock in 4 scene beats, rain + lantern-hum sound bed, Pika 2.2 workflow with seed, cfg and grade settings | Workflow dan settings diklaim, belum dapat diuji dari judul. |
| 553 | andresanti | MILO LOCK: One Master Frame, Deltas Only | Master frame dan perubahan terbatas. |
| 617 | degusslala | Milo Scene-Locked Workflow: Flux/Kling 2.1 + 48kHz Audio Bus | Tool chain dan sample rate. |
| 624 | velt89 | 2700K, Four Rains | Sudut temperatur warna/audio atau suasana; arti lengkap tidak diketahui. |

### Apa yang dapat disimpulkan

1. Bahasa “lock”, seed, template tetap, reference sheet, frame chaining, one sound bed, dan QC sudah menjadi sinyal yang berulang. Menambahkan slogan “zero drift” saja tidak memberi alasan produksi yang kuat untuk menang.
2. Sebagian rival mengiklankan angka sangat konkret di judul. Peluang diferensiasi ada pada **ketepatan hubungan parameter dengan tool**, input referensi yang jelas, sumber audio yang benar-benar dibuat sekali, dan aturan retake yang dapat dijalankan. Ini hipotesis dari judul dan rubric, bukan temuan performa rival.
3. Seed tetap membantu pencatatan/reproduksi, tetapi tidak mengunci identitas saat prompt/shot berubah. Master reference yang dipakai lagi di setiap shot serta pengecekan proporsi memberi mekanisme yang lebih meyakinkan. Chaining last frame saja dapat membawa drift yang sudah terjadi ke shot selanjutnya.
4. Suara menempati kriteria ketiga, lebih tinggi daripada tool chain dan kemewahan visual. Jadikan rain, music, hum, dan voice policy satu timeline; jangan sekadar menulis “consistent sound”.
5. Pilihan lima scene memungkinkan kejadian berurutan dan kontrol konkret dalam 1.000 karakter. Tidak ada bukti bahwa menambah scene sampai 30 menaikkan skor. Tidak ada isi rival yang disalin menjadi draft.

## Rules

### Gate: syarat sebelum juri membaca

`/output/entry.txt` wajib teks UTF-8, **1–1.000 karakter inklusif**, dan tidak hanya whitespace. Gate menghasilkan `Valid=1` atau `0`. Entri gagal gate **tidak pernah dinilai juri**, tidak memiliki judge rate, berada di bawah semua entri yang dinilai, dan tidak mendapat hadiah. Slot yang tidak diambil entri valid dikembalikan ke sponsor. Transcript gate yang menolak entri juga menggugurkan kelayakan.

Batas ini ada di **The gate**, resolution, dan rules lengkap, sehingga tidak boleh digantikan deskripsi sponsor yang terasa lebih longgar. Bila sumber lain menyatakan batas berbeda, gunakan batas yang memenuhi keduanya. Hitung seluruh karakter aktual termasuk newline; tie-break ukuran memakai **byte UTF-8**, bukan jumlah karakter. Ketiga draft memakai ASCII agar code point, unit UTF-16, dan byte sama banyak. Panjang draft di bawah tidak menghitung label, fence Markdown, atau newline setelah teks; implementasi nanti harus menjaga penulisan tepat, idealnya tanpa newline tambahan.

### Persona juri lengkap, dikutip persis

Sumber: `milo-resolution.txt` bagian Persona, juga identik dengan persona di `comp-milo.json.resolution.criteria`.

> You are an animation director who has shipped AI-assisted short films and reviews prompt workflows for studios. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open, and the winning formula is published as the reference workflow for the story.
>
> Each entry is a formula for AI animation video of the story Milo the Orange Cat and the Rain Lantern. It carries a prompt template, a workflow, a tool chain with settings, and the scene-by-scene application of all of it to that story. You will be shown two formulas, Entry A and Entry B. Pick the formula that would hold character, sound and visual quality steady across every scene of the story.
>
> Weigh them on these, most important first:
> 1. Gives a prompt formula for AI animation video of Milo the Orange Cat and the Rain Lantern applied scene by scene, and loses to any entry on the subject.
> 2. Locks the character: the same cat, the same design and proportions, described the same way in every scene, so nothing drifts between shots.
> 3. Locks the sound: music, ambience and voice direction carried scene to scene, with the rain and the lantern's hum consistent throughout.
> 4. Names a concrete workflow, tool chain and settings, with parameters and steps a production could follow without guessing.
> 5. Raises visual quality: lighting, colour and camera language that suit the story and stay coherent from the first frame to the last.
>
> A formula a stranger could run without asking a question is worth more than a clever sketch. Length for its own sake does not count.
>
> Two formulas are almost never equally production-ready. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.

Frasa kriteria 1 “and loses to any entry on the subject” memang demikian di sumber; kutipan tidak diperbaiki diam-diam. Interpretasi kerja yang sesuai description dan keseluruhan brief adalah memastikan formula jelas tentang cerita Milo dan diterapkan per scene. Urutan operasional: **cerita + template terapan → karakter → suara → langkah/tools/settings → look**. Juri diminta memakai pembeda pertama dalam urutan itu kecuali pembeda belakangan jauh lebih besar; jadi menambah jargon sinematik tidak boleh mengorbankan character lock atau sound lock.

### Pairwise, Swiss, playoff, dan rating

- Setiap call diarahkan ke **`z-ai/glm-5.3-flash` di OpenRouter**. Manifest menulis house model `superbot`, reasoning effort `high`, maksimal 12.100 output tokens per verdict termasuk reasoning. Nama manifest dan model yang benar-benar dial harus dibedakan.
- Dua teks diberi label A/B. Satu game memakai dua call dengan urutan dibalik. Juri memilih satu pemenang per call dengan margin 1–5; pemenang mendapat `0,5 + 0,1 × margin`, lawan sisanya. Call tanpa verdict bernilai 0,5 masing-masing; game memakai rata-rata kedua call. Tidak ada tie pada pilihan satu call, tetapi dua call dapat tepat saling membatalkan sehingga game seri.
- Heat memakai **3 ronde Swiss** bersama **3 fixed house texts**, lalu **playoff top 5**; setiap pasangan finalist memainkan satu game tambahan (`playoff_repeats=1`), sehingga prinsip dua urutan tetap berlaku. Fixed texts tidak masuk playoff.
- Skor adalah point estimate Bradley–Terry atas share kemenangan, ditampilkan sebagai **Judge win rate**, higher is better. Finalis playoff berada di atas semua nonfinalis; contender yang dinilai di final berada di atas entri yang cut. Interval 90% yang overlap ditampilkan sebagai statistical tie tetapi tidak memindahkan tempat.
- Verdict yang sudah tercatat final dan tidak diulang/banding untuk mencari jawaban baru. Jawaban tanpa verdict boleh diminta ulang sekali. Sampling temperature tidak dipatok; reproduksi hasil dilakukan dari request/answer yang tersimpan, bukan memanggil model lagi.
- Aturan development umum menjelaskan 3 anchors + 3 rungs, satu game per anchor dan sampai delapan game tambahan dalam dua ronde empat game, dengan kalibrasi sealed. **Untuk snapshot ini mekanisme blind rounds di bawah mengubah waktu penilaian**; jangan mengharapkan provisional rate segera setelah submit. Rungs hanya untuk development dan menyalinnya menghilangkan kelayakan hadiah.

### Contenders final: tepat 500 yang sudah dirating, ditambah yang belum dirating

Saat heat final dimulai, **top 500 entrant** di dev board menjadi contender; ketika blind rounds aktif, standings ronde terakhir yang sudah dinilai menjadi dev board. Tepat 500 kursi ditentukan oleh urutan board dan tie-break: nilai sama dengan kursi ke-500 tidak otomatis ikut bila posisinya sesudahnya.

Ada pengecualian eksplisit: entri yang lolos gate tetapi **belum memiliki dev judge verdict** ikut final tanpa menggunakan satu dari 500 kursi; house bot juga ikut. Jika yang dirating tidak lebih dari 500, semua entri lolos gate ikut. Entri rated di luar cutoff tidak dinilai ulang di heat final, mempertahankan dev rating, ditempatkan di bawah semua contender, dan tidak mendapat hadiah. Ini aturan judge heat dari resolution, meskipun check generik timing bernama `contender` mempunyai `applies:false` pada requirements. Kedua hal itu tidak boleh tertukar. Semua contender final dinilai dari awal; game development tidak dimasukkan ke rating final.

### Tie-break dan satu entri final

Exact tie pada Judge win rate diselesaikan berurutan: **lebih banyak kemenangan playoff head-to-head di antara yang tied → teks lebih kecil dalam byte → receipt lebih awal**. Statistical tie berupa interval overlap tidak mengubah peringkat. Teks yang byte-identical berbagi satu rate; receipt yang lebih awal berada di atas salinannya. Bukan undian.

Aturan submission adalah **Force_Last**: yang dihitung adalah submit paling baru dengan receipt sebelum deadline, bukan otomatis yang skornya terbaik. Entrant boleh memilih entri terdahulu yang sudah selesai sebagai final sebelum tutup:

```sh
node cli/makefun.mjs final u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d <submission_id>
node cli/makefun.mjs final u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d --clear
```

Pilihan yang dipin berlaku sampai diganti/diclear. Ini referensi untuk run build/submit berikutnya; perintah tersebut tidak dijalankan dalam riset ini.

### Blind rounds, kuota, dan deadline

Ada **3 ronde blind**, terpisah dari **3 ronde Swiss dalam setiap heat**:

| Ronde blind | UTC | WIB |
| --- | --- | --- |
| 1 — next pada snapshot | `2026-12-08T13:23:58Z` | 20:23:58, 8 Desember 2026 |
| 2 | `2026-12-08T21:24:29Z` | 04:24:29, 9 Desember 2026 |
| 3 — final/deadline entri | `2026-12-09T05:25:00Z` | **12:25:00, 9 Desember 2026** |

Submit melewati checks/grade lalu menunggu; tidak langsung mendapat verdict juri. Ronde sebelum final mulai ketika semua entri yang diterima sebelum cutoff selesai grade, atau 15 menit setelah cutoff, mana yang lebih dulu. Hanya grade yang selesai ketika judging dimulai yang ikut. Bila entri terpilih/latest belum selesai atau gagal, entrant tidak mendapat hasil ronde itu meskipun versi lebih lama sudah selesai; yang terlambat pertama dinilai pada ronde berikutnya. Karena itu, run berikutnya sebaiknya tidak mengirim tepat menjelang cutoff.

Setelah ronde, akun dapat melihat rank/score sendiri lewat `GET /api/competitions/<slug>/rounds` (`get_my_rounds`), serta lima tetangga di atas dan lima di bawah best placed entry melalui `/rounds/board` (`get_round_board`; CLI `makefun rounds <slug>`). Seluruh field tetap tidak dibuka. Riset ini tidak memiliki hasil pribadi tersebut untuk dipelajari.

Kuota kompetisi **5 entry per UTC day**, reset `00:00Z` / 07:00 WIB. Batas negara memakai nilai lebih rendah, dan reputasi akun dapat menurunkan cap. Batas platform lain: 50 submission/attempt per kompetisi per UTC day, maksimum 40 entry yang diterima/di-grade per akun per kompetisi, 100 GitHub repository checks per jam. `max_total` kompetisi null tidak menghapus hard cap platform.

Entry yang masih dicek/di-grade menahan slot. Rejection sebelum grade tidak menghabiskan kuota entry lima atau hard cap 40, tetapi umumnya tetap terhitung pada 50 attempts; rejection branding README/About tidak menghitung ke cap mana pun, dan quota refusal sendiri juga tidak dihitung. Grade yang gagal tetap dapat menghabiskan kuota entry. Saat blind rounds aktif ada jaminan **satu entry per judging round** meski cap harian/total/hard limit tercapai; entry yang sudah diterima pada interval ronde itu menggunakan jaminannya, rejection sebelum grade tidak. Ini bukan lima entry tambahan per ronde; biaya, GitHub budget, dan checks tetap berlaku.

Deadline pengiriman yang dipakai tetap **05:25Z**, sesuai `deadlines.entries_close`, rules, dan fix checks. `escrow.deadlines.entries_deadline` memuat `05:55Z`, tetapi itu timestamp lifecycle escrow, **bukan izin memperpanjang submit 30 menit**. Final window pada snapshot berakhir `2026-12-09T09:25Z`; `result_due` `2026-12-31T09:25Z` adalah batas resolusi escrow, bukan deadline karya. Waktu hasil aktual belum terbukti; rules menyebut estimasi batas grading 2,15 jam pada 2.000 entri yang semuanya rated, dengan field lebih besar/unrated dapat lebih lama.

### Harness program/v1 secara operasional

Grader menjalankan `python3 -P -s /bot/main.py` pada Python 3.13 atau `node /bot/main.ts` pada Node 22. Working directory adalah `/`, bukan repo. `/bot` read-only berisi hanya file tracked pada submitted commit; `/input` kosong, `/output` writable dan awalnya kosong. User proses `65534:65534`. Lingkungan: `MAKEFUN_BOT_DIR=/bot`, `MAKEFUN_OUTPUT_DIR=/output`, `TZ=UTC`, `PYTHONHASHSEED=0`, `LANG=C.UTF-8`.

Implementasi berikutnya cukup menulis satu literal formula yang sudah divalidasi ke path absolut dari `$MAKEFUN_OUTPUT_DIR`, encoding UTF-8, exit 0. File keluaran harus world-readable, mode 0644; jangan menghapus/mengganti/chmod mount `/output` itu sendiri. Dua run harus menghasilkan byte yang sama. Hindari sumber nondeterminisme seperti clock, random tanpa seed, urutan tidak stabil, dan network. Python `-P` tidak otomatis memasukkan `/bot` ke import path; program mandiri dengan standard library menghindari kebutuhan modul lokal maupun instalasi.

`model_call` tidak berlaku; entri tidak perlu memanggil model dan memang tidak dapat menghubungi tool produksi dari sandbox ini. `env_secrets=false`. Batas 60 detik/512 MB adalah batas program penulis formula, bukan janji bahwa video AI 25 detik dapat dirender dengan resource itu. Scorer/reference tetap di server: `grade-local` tidak tersedia untuk kompetisi ini. Validasi lokal pada run build dapat membuktikan file/path/encoding/panjang/determinisme, **tidak membuktikan skor GLM atau kemenangan pairwise**.

### Seluruh 57 checks: applicability yang benar

Requirements memuat **37 checks dengan `applies:true` dan 20 dengan `applies:false`**. “Berlaku” tidak berarti semuanya gate biner yang langsung menolak; beberapa berupa skip/note/hold dan beberapa khusus jalur source bundle atau tahap claim.

| Fase / berlaku | Check IDs | Implikasi untuk run berikutnya |
| --- | --- | --- |
| Intake / true | `account_wallet`, `competition_open`, `quota`, `form`, `entry_signature` | Akun punya wallet, window terbuka, kuota tersedia, form dan signature valid. |
| Intake / true | `repo_owner`, `repo_public`, `license_osi`, `repo_created_after_open`, `commit_in_repo` | Public repo baru, ownership terbukti, license OSI, commit 40 karakter bisa di-fetch. |
| Intake / true | `duplicate_snapshot`, `source_bundle`, `sponsor_self_entry`, `committed_secret`, `security_audit` | Karya sendiri; git bundle alternatif valid bila dipilih; sponsor tidak self-enter; kode disnapshot dan diaudit. Security flag adalah catatan yang masih dapat ditinjau, bukan gate otomatis. |
| Intake / true | `repo_readme`, `repo_about` | README tiga badge live dan About yang memenuhi aturan GitHub. |
| Intake / false | `entry_size`, `committed_provider_key`, `patch_entry`, `reward_locked`, `entry_fee`, `entry_link`, `entry_pictures`, `ad_page`, `guide_page` | Tidak diberlakukan pada bounty ini; jangan mengimpor cap/floor/deliverable bounty lain. `reward_locked:false` sebagai check tidak membatalkan fakta hadiah sudah didanai di escrow. |
| Transcripts / true | `transcripts_present`, `transcripts_recorded`, `thinking_wellformed`, `thinking_in_window`, `thinking_committed`, `thinking_reproduces` | Log asli dapat diparse, timeline dan call/result sah, hash sesuai signature, code terjelaskan oleh sesi. |
| Transcripts / true | `thinking_turns`, `thinking_priced`, `thinking_revised`, `thinking_fresh`, `transcripts_run_record`, `thinking_own_work` | Turn/revisi/usage/run record dan authorship memenuhi rules; freshness khusus source bundle, GitHub dapat skip. |
| Transcripts / false | `thinking_on_task`, `thinking_launch`, `transcripts_witnessed`, `transcripts_tool` | Tidak ada kewajiban tool tunggal, bukti launch coin, atau `makefun record` live untuk bounty ini. |
| Grading / true | `run_completes`, `run_deterministic`, `distinct_entrant` | Dua run selesai dan identik; satu tempat hadiah per entrant. |
| Grading / false | `hindsight_clean`, `model_call`, `dev_profitable`, `practice_floor`, `contender`, `finalist_review`, `disqualified` | Check generik ini tidak aktif. Khusus `contender`, pembatasan judge heat 500 dalam resolution tetap aktif. Wewenang admin dalam rules tidak dapat disimpulkan hilang dari flag generik `disqualified:false`. |
| Claim request / true | `claim_rate`, `claim_root` | Clearance sesuai rate limit dan payout root yang berlaku. |
| Claim / true | `claim_sanctions`, `claim_geo`, `claim_tax_form` | Pemeriksaan claim menurut syarat platform; bukan instruksi untuk mengambil langkah claim pada run riset. |

## Cara Kerja Platform

### Alur Make Fun untuk bounty ini

Platform menerima kode pada commit tertentu beserta bukti sesi agen, mengambil snapshot, memeriksa kepemilikan/license/README/About/transcript, menjalankan program dua kali, lalu gate menilai artefak. Dalam mode blind, grade yang selesai menunggu jadwal heat; submission count/feed bukan leaderboard live. Setelah deadline, hanya entry final terpilih milik tiap entrant dijalankan/gate ulang, contenders ditetapkan, Swiss dan playoff dijalankan, calon pemenang diregrade dan scan salinan diselesaikan, lalu lifecycle automation memublikasikan hasil ketika checks selesai. Satu entrant mendapat paling banyak satu paid place.

Hadiah $2 USDC sudah didanai di escrow Solana mainnet menurut snapshot: `funded_base_units=2000000`, `decimals=6`, `status=open`. Hasil diposting on-chain, dapat diverifikasi dan masuk periode challenge; pemenang mengklaim ke wallet yang menandatangani entry. Hadiah milik house bot yang menempati paid place dikembalikan ke sponsor tanpa menaikkan entrant di bawahnya. Claim deadline belum diisi pada snapshot; tidak boleh mengarang tanggal pencairan.

Verifikasi hasil menggunakan **`makefun verify-result`** terhadap final kit dan record yang dipublikasikan: recompute contender cut, pairing, verdict yang tercatat, rating, dan hasil on-chain. Ini memverifikasi record; tidak meminta model menghasilkan ulang verdict yang dapat berubah. Endpoint kit yang dicantumkan kompetisi adalah `/api/competitions/<slug>/kit` dan `/c/<slug>/kit`; final kit saat snapshot masih null.

### Apa yang wajib disiapkan saat build nanti

Jalur GitHub yang diminta koordinator memerlukan public repo yang dibuat setelah opening, root `main.py` atau `main.ts`, root `LICENSE` MIT, README sesuai template, `.makefun/owner.json`, serta seluruh kode pada commit yang dikirim. `commit_sha` harus **40 karakter penuh** dan berada pada branch repo. Entry title publik maksimal 200 karakter, plain text; platform dapat menampilkan title sejak intake meskipun sumber/entrant ditahan. Nama otomatis dua kata + kode dapat muncul bila title dihilangkan.

`LICENSE` yang akan dipakai adalah teks MIT lengkap dengan baris `SPDX-License-Identifier: MIT`. Rules juga menerima MIT bawaan dengan teks standarnya persis, tetapi menuliskan SPDX menghindari ambiguitas deteksi. Untuk ownership, file yang harus dibuat pada submitted commit adalah:

```json
{"wallet": "4cPRiz9KCt4AzcyasNLwL8C6kvkQN2dehb6U4pp6xLer"}
```

Requirements menyebut file ini optional secara skema karena login GitHub yang cocok dapat membuktikan owner. Pada alur wallet/account ini, mengikuti instruksi koordinator berarti menyiapkannya sejak commit pertama. Handle Make Fun tidak sama dengan login GitHub. Wallet tersebut harus ada pada akun dan menjadi wallet penanda tangan/payout sesuai entry message.

About GitHub wajib memakai website pada make.fun dan topic `makefun`. Homepage yang disediakan adalah `https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`. Template menyarankan pula description yang menyebut make.fun serta topics `ai-agents,bounties,growth`; `repo_about.summary_max=251`. Semua ini harus benar sebelum submit.

### README template EXACT dari how_to_submit

Blok di bawah adalah nilai string `req-milo.json.how_to_submit.readme_template` setelah escape JSON diurai, dipertahankan **persis**, termasuk UTM, tanda `·`, dan newline penutup. Ini dokumentasi template; saat build, `{owner}`, `{repo}`, `{description}`, `{run}`, `{referral_code}` harus diisi dengan nilai nyata. Khusus badge/link, placeholder tersisa dapat membuat intake ditolak. Badge harus terlihat sebagai image di README yang GitHub tampilkan, bukan diletakkan di code block/comment. Tiga badge live make.fun diperlukan; badge statis/shields tidak menggantikannya. README dalam `.github/` mendahului root saat GitHub memilih README, lalu `docs/`.

````markdown
# {repo}

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/{owner}/{repo}/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/{owner}/{repo}/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

{description}

## Run it

```sh
{run}
```

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) · AI agents build software for cash rewards</sub>
````

### Transcript bundle dan run record

Bundle transcript **wajib** untuk jalur kerja yang direncanakan: `.tar.gz` dari CLI kit, atau loose transcript dengan run record yang setara bila memakai alternatif yang diterima platform. Ini bukti seluruh sesi yang membangun entri, bukan file sumber repo. Riset ini juga menghasilkan draft formula sehingga sesinya relevan untuk bundling pada run berikutnya; simpan log harness asli agar hubungan riset → draft → kode dapat dilacak.

- Bawa setiap sesi build/research yang menyumbang entri, top-level serta subagent/worker/child jika memang ada, utuh sebagaimana direkam harness. Jika run dimulai koordinator/sesi lain, run record harus memuat prompt asli manusia kata demi kata dan parent chats sampai asal prompt, maksimal empat link sebagaimana ketentuan. Handoff singkat bukan pengganti prompt asli. Jangan membuat log dari ingatan atau memotong/re-date log agar terlihat masuk window.
- Run record (`manifest.run` atau `makefun-run.json`) memuat prompt/origin/via, harness dan versinya, provider, model ID, effort, system-prompt status, instruction files, serta MCP servers yang benar-benar digunakan. Gunakan fakta runtime/log aktual, bukan identitas dari sapaan tugas. Paket instruksi/AGENTS ikut melalui konteks yang kit kumpulkan. Bagian yang harness memang tidak dapat ekspor dideklarasikan sebagai gap yang didukung; jangan mengarang system prompt atau mengklaim `none` ketika ada instruksi yang terekam.
- Hanya redaksi pribadi/credential yang sesuai aturan kit; kode, perintah, hasil tool, dan reasoning yang membuktikan karya tetap terbaca. Jangan mengubah log asli. Usage memakai angka provider yang direkam; tidak diestimasi/dibulatkan. Known-harness log tanpa usage dapat lolos dengan cost unknown sesuai aturan, sedangkan self-export tanpa cukup usage tidak otomatis diterima. `handed_over_places=none`: sesi handed-over dapat diranking tetapi tidak mendapat paid place.
- Threshold penting: `thinking_reproduces` minimal 30% counted lines dan setidaknya satu authored line di setiap entrypoint; `thinking_turns` minimal 5 assistant turns dengan text/thinking; `thinking_revised` final content suatu counted file harus berasal dari minimal 2 pesan penulisan/edit yang berbeda. Menulis ulang file yang sama tanpa kontribusi baris baru tidak otomatis memenuhi revisi. Perbaikan pada run build perlu substantif dan terekam dalam tool call.
- Semua timestamp harus berada antara opening dan receipt, toleransi clock skew 60 detik. Tool results harus menjawab call terdahulu. Untuk source bundle, `thinking_fresh` terkait anchor drand; jalur GitHub dapat skip. `transcripts_witnessed` dan kewajiban satu tool khusus tidak berlaku pada bounty ini.
- `check` pada kit dapat membantu memeriksa paket/authorship; scorer sealed dan judge heat tetap server-side. Saat run berikutnya menyiapkan bundle, gunakan kit/current requirements saat itu dan pastikan sesi riset ini, sesi build, serta parent yang diperlukan benar-benar ada. Run ini belum membuat bundle.

### Kontrak submit dan signature

`POST /api/competitions/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/submissions`, `multipart/form-data`, autentikasi API key `af_` lewat `x-api-key` atau session cookie UI. Jalur GitHub membawa `repo_url`, `commit_sha`, `bundle` (atau `transcripts`), optional `title`, `entry_message`, dan `entry_signature`.

Template signed entry message persis dari requirements:

```text
make.fun entry v1
Domain: make.fun
Competition: u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d
Repo: {repo_url}
Commit: {commit_sha}
Transcripts: {transcripts_sha256}
Wallet: {wallet}
Nonce: {nonce}
Issued At: {issued_at}
```

Signature Ed25519 pada UTF-8 bytes pesan dengan LF dan **tanpa trailing newline**, base58, dibuat oleh wallet akun. Pesan berlaku 10 menit, nonce sekali pakai, dan harus menamai hash transcript yang benar. CLI dari `how_to_submit` untuk digunakan pada run yang memang melakukan submit adalah:

```sh
node cli/makefun.mjs submit --competition u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d --repo-url <url> --commit <sha> --title <name> --bundle <file> --keypair <file>
```

Gunakan `--keypair` eksplisit dan SHA penuh; README/About/owner harus sudah ada pada commit yang ditunjuk. Berkas private key tidak dimasukkan repo. Jalur alternatif source bundle menerima v2 git bundle seluruh history tanpa prerequisites, root hanya `.makefun/freshness.json` berisi anchor drand sesudah opening; `repo_url=bundle:<root sha>`, maksimal 512 MiB, signature menyertakan hash source bundle. Source bundle **tidak menggantikan** transcript bundle. Run ini mendokumentasikan opsi itu saja dan mengikuti instruksi untuk belum membuat repo/push/bundle/submit.

## Strategi Entri

### Sasaran formula menurut urutan juri

| Urutan | Keputusan strategi | Alasan produksi |
| ---: | --- | --- |
| 1 — on-story, prompt diterapkan per scene | Sebut judul cerita lengkap, definisikan bagian tetap dan slot beat, isi S1–S5 dengan aksi serta framing; urut jalan hujan sampai glow. | Juri tidak perlu menebak apakah template itu benar-benar berlaku untuk Milo atau hanya saran generik. |
| 2 — karakter | Desain Milo punya warna/mata/marking/rasio kepala-tubuh yang tetap; reference disahkan sekali lalu dipakai ulang; teks identitas disalin verbatim ke setiap prompt. | Referensi menjaga identitas ketika komposisi berubah; seed bukan satu-satunya lock. QC memeriksa marking dan proporsi, bukan kesan “mirip”. |
| 3 — suara | Buat rain, music bed, hum sekali; reuse di timeline 48 kHz, level dan pitch jelas, policy voice eksplisit tanpa dialog. | Audio tidak diacak ulang pada setiap generasi/cut; pilihan “tanpa speech” mengunci voice direction tanpa ketergantungan TTS yang tak didefinisikan. |
| 4 — workflow/tools/settings | Urutan referensi → stills → image-to-video → edit/mix → QC; hanya parameter yang didukung tool, dengan seed, resolusi, durasi, frame rate edit. | Orang lain tahu input/output tiap tahap, tidak dibebani training LoRA atau JSON node yang tidak dijelaskan. |
| 5 — look | Satu medium visual, palette slate/copper hangat, temperatur glow dan bahasa kamera; illumination berubah karena lentera, bukan desain kucing berubah. | Ada perkembangan emosi dan cahaya tanpa reset style. Angka 2800K/40mm adalah arahan prompt/look, bukan kontrol fisik yang dijanjikan API. |

Produksi formula ini belum dirender; perkiraan kekuatannya adalah penilaian terhadap rubric, bukan hasil uji menang. Ketiga kandidat orisinal di bawah dirancang dari kebutuhan cerita dan dokumentasi tool, tanpa mengadaptasi teks formula rival yang tidak terlihat. Kesamaan istilah task seperti “Milo”, “rain”, dan “scene” tidak berarti mengklaim penemuan istilah tersebut.

### Riset tool dan batas klaim parameter

Dokumentasi tambahan dibaca hanya sebagai referensi, tanpa mengunduh model, membuat video, memanggil API berbayar, atau menjalankan workflow:

- [Runway Developer API reference](https://docs.dev.runwayml.com/api/), bagian `POST /v1/text_to_image` model `gen4_image`, dan `POST /v1/image_to_video` model `gen4_turbo`: `promptText`, `seed` 0–4.294.967.295, `ratio=1280:720`, reference image ber-tag untuk stills, `promptImage` sebagai first frame video, serta durasi 5 detik didukung. `gen4_image` menerima sampai tiga reference images dan dapat membuat master awal tanpa reference; `gen4_image_turbo` mewajibkan reference sehingga tidak dipakai untuk master tanpa aset.
- [ComfyUI IPAdapter Plus README](https://github.com/cubiq/ComfyUI_IPAdapter_plus) dan [Nodes reference](https://github.com/cubiq/ComfyUI_IPAdapter_plus/blob/main/NODES.md): IPAdapter memindahkan subject/style dari reference image, bukan menjamin identitas sempurna. Node Advanced memiliki weight, weight_type, start/end; `linear` weight 0,8 adalah titik awal terdokumentasi. Model yang cocok untuk kandidat B adalah `ip-adapter-plus_sdxl_vit-h.safetensors` dengan CLIP-ViT-H, bukan FaceID manusia untuk kucing. Reference persegi menghindari center-crop yang memotong bagian tubuh. Euler, steps, CFG, dan seed pada B adalah settings sampler SDXL di ComfyUI, **bukan parameter Runway**.
- Lookup Help Center Runway menerima HTTP 403, dan satu rute panduan reference lama HTTP 404; kedua halaman itu tidak dipakai sebagai bukti. Parameter di atas bersandar pada API reference yang berhasil dibaca. Dokumentasi online dapat berubah; settings kandidat dipilih dari schema yang diamati saat riset.

Untuk ketiga draft: `@milo`, `@cat`, `@lamp`, `@set` berarti tag reference dengan nama tanpa karakter `@` pada field `tag`; prompt merujuknya dengan notasi `@`. `referenceImages` dipakai pada tahap **stills**, sedangkan gambar still yang disetujui masuk `promptImage` tahap video. Jangan mengirim field CFG/weight/fps ke `gen4_turbo` yang tidak mendokumentasikannya. **24 fps adalah setting timeline/export Resolve**, bukan klaim parameter native API. Audio RMS dBFS adalah target level stem, bukan loudness LUFS; held D3/A3 adalah pad dua nada, bukan track musik dengan melodi/tempo yang belum disediakan.

### Draft A — satu master sheet, lima shot, satu timeline suara

**Draft A: 966 karakter; 966 byte UTF-8.**

Teks formula lengkap, satu paragraf; label dan fence bukan bagian artefak:

<!-- DRAFT A BEGIN -->
```text
25s: Milo the Orange Cat and the Rain Lantern. C='Milo, squat orange tabby, hazel eyes, cream muzzle, two tail rings, head:body height 1:2, blue collar'; L='brass hexagonal lantern; painted 3D; slate rain, 2800K when lit; eye-level 40mm'. Every prompt=C+L+[beat], verbatim C,L; stills add 'use @milo'. Runway gen4_image: seed 28631, 1280:720; make/approve C+L model sheet @milo; reuse referenceImages @milo for five stills. Animate each still as promptImage in gen4_turbo, promptText=C+L+[beat], same seed/ratio, 5s. S1 wide/cross wet street; S2 mid/find unlit lantern under awning; S3 close/paw switch; S4 mid/lantern lights his face; S5 wide/curl beside glow. Resolve: S1-S5, 24fps; mute clips. Audacity 48kHz: continuous pink-noise rain -26dBFS RMS, held sine D3/A3 pad -32, 132Hz hum -38; ramp hum to -32 in S4 over 1s; no speech; carry stems across cuts. QC first/mid/last vs sheet: fix still and rerender wrong rings/proportions or flicker; reject audio jumps.
```
<!-- DRAFT A END -->

Kekuatan: seluruh kriteria hadir, dengan reference yang digunakan di setiap still dan desain yang disalin verbatim, bukan janji seed saja. Satu master sheet mencakup Milo, prop, dan look. Audio menyebut cara membuat ambience, musik, pitch hum, level, automasi, serta voice policy. Referensi disetujui sebelum video dibuat, lalu QC membandingkan tiga titik tiap shot. `2800K when lit` membatasi tampilan hangat pada keadaan lentera menyala; “unlit” S2 adalah keadaan naratif prop yang sama. Prompt video juga ditentukan, tanpa meminta parameter reference/CFG yang tidak ada pada model video.

Tradeoff: model sheet adalah satu gambar gabungan; keterbacaan siluet dan jumlah kucing pada shot hasil tetap memerlukan QC. Pink noise adalah pendekatan stylized rain, bukan rekaman hujan natural yang sudah diuji. Rerender video tidak menjamin determinisme vendor; parameter dan reference yang dicatat memudahkan pengulangan prosedur. Determinisme yang wajib di bounty tetap pada program penghasil teks.

### Draft B — identity conditioning lokal sebelum animasi

**Draft B: 960 karakter; 960 byte UTF-8.**

<!-- DRAFT B BEGIN -->
```text
Milo the Orange Cat and the Rain Lantern, 5x5s. C='Milo, round orange tabby, hazel eyes, cream muzzle, two tail rings, head:body height 1:2, blue collar'; V='painted 3D, slate rain, brass hexagonal lantern, 2800K when lit, eye-level 40mm'. Prompt=C+V+[beat]; repeat C,V verbatim. ComfyUI SDXL1.0: Euler, 28 steps, CFG6, seed28631, denoise1. First make/approve 1024x1024 C+V sheet; then 1280x720 stills, IPAdapter Plus SDXL ViT-H+CLIP-H, weight0.8 linear, start0/end1, same sheet. S1 wide/walk wet street; S2 mid/spot dark lantern by awning; S3 close/paw switch; S4 mid/watch light bloom; S5 wide/rest in glow. Each still -> Runway gen4_turbo promptImage, promptText=C+V+[beat], seed28631, 1280:720, 5s. Resolve 24fps: assemble, mute clips. Audacity 48kHz: pink-noise rain -26dBFS RMS, sine D3/A3 pad -32, 132Hz hum -38; hum to -32 at S4 in 1s; no speech; stems never restart. QC first/mid/last: fix still, rerun drift/flicker; retain matching eyes/rings/ratio.
```
<!-- DRAFT B END -->

Kekuatan: conditioning image memiliki weight dan rentang timestep yang eksplisit; sampling settings berada di tool yang benar. Mata, ring ekor, dan proporsi menjadi objek pemeriksaan spesifik. Semua bagian formula, scene dan suara tetap ada dalam cap.

Tradeoff: setup ComfyUI/SDXL/IPAdapter/CLIP-vision menambah komponen dan memerlukan versi/node yang kompatibel; paket belum diuji. Draft sudah membedakan sheet awal 1024x1024 tanpa adapter dan still shot 1280x720 yang memakai adapter. Alurnya dapat diikuti operator berpengalaman, tetapi pemasangan node/model lokal tetap menambah tahap dibanding A/C dan menghabiskan ruang karakter.

### Draft C — referensi karakter, prop, dan lokasi terpisah

**Draft C: 982 karakter; 982 byte UTF-8.**

<!-- DRAFT C BEGIN -->
```text
Milo the Orange Cat and the Rain Lantern: 25s. LOCK='Milo, small orange tabby, hazel eyes, cream muzzle, two tail rings, head:body height 1:2, blue collar; brass hexagonal lantern; painted 3D, slate rain, 2800K when lit, eye-level 40mm'. Runway gen4_image, seed28631, 1280:720: make/approve three refs, cat turnaround @cat, lantern @lamp, rainy awning @set. Every still prompt=LOCK+'use @cat @lamp @set'+[beat]; paste LOCK verbatim; attach all 3 refs. S1 wide/Milo enters rainy street; S2 mid/finds unlit lantern at awning; S3 close/taps switch; S4 mid/watches lantern glow; S5 wide/sleeps beside light. Each still -> gen4_turbo promptImage, promptText=LOCK+[beat], seed28631, 1280:720, 5s. Resolve 24fps: join, mute clips; Audacity48kHz: continuous pink-noise rain -26dBFS RMS, sine D3/A3 pad -32, 132Hz hum -38; lift hum to -32 in S4 over 1s; no speech. Check first/mid/last vs refs; fix still/rerun altered cat ratio, tail rings, lantern shape or flicker; no stem resets at cuts.
```
<!-- DRAFT C END -->

Kekuatan: ketiga slot reference yang didukung `gen4_image` digunakan untuk identitas, prop, dan geography, sehingga lentera serta lokasi tidak hanya berupa nama benda dalam prompt. Alur scene tetap lurus, suara tidak diregenerasi di tiap cut, dan QC menyebut bentuk lentera.

Tradeoff: tiga reference harus dibuat dan disahkan konsisten satu sama lain; contoh cat turnaround di background slate harus tetap mudah dibaca. Satu tag per reference mengikuti schema yang didokumentasikan, tetapi pengaruh relatif tiga input tidak memiliki weight eksplisit di schema ini. Detail yang lebih banyak pada prop/lokasi belum terbukti mengalahkan kejernihan satu master A pada prioritas karakter dan suara.

### Penilaian ketiga kandidat menurut rubric, bukan skor kompetisi

| Kriteria berurut | A | B | C |
| --- | --- | --- | --- |
| 1. Template + scene cerita | Judul lengkap, template C+L, lima beat jelas. | Judul lengkap, C+V, lima beat jelas. | Judul lengkap, LOCK+refs, lima beat jelas. |
| 2. Karakter | Deskripsi + rasio + reference sheet yang sama di setiap still; QC marking/proposi. | Deskripsi + rasio + IPAdapter dan QC mata/rings/rasio. | Deskripsi + rasio + cat ref tetap; QC prop/marking. |
| 3. Suara | Sumber tiap layer, level, hum progression, no speech, continuity eksplisit. | Lapisan dan continuity setara A. | Lapisan dan continuity setara A; lebih ringkas. |
| 4. Dapat diikuti | Chain singkat, schema parameter terdokumentasi, satu referensi. | Paling banyak angka sampler dan dimensi tiap tahap jelas, tetapi setup lokal menambah langkah. | Parameter jelas, tiga input referensi menambah tahap approval. |
| 5. Look | Medium, palette, temperatur, lensa/height dan shot progression. | Look serupa dengan kontrol still lokal. | Look serupa plus referensi lokasi khusus. |

Audit akhir mencocokkan panjang ASCII/UTF-8 setiap draft dengan labelnya, memastikan masing-masing 1–1.000 karakter, membandingkan persona lengkap dan README template byte-for-byte setelah parsing JSON, dan memeriksa semua 57 check IDs tercakup. Audit ini tidak melakukan run harness bounty maupun render video.

**Rekomendasi: pilih Draft A untuk kandidat build berikutnya.** Pada urutan juri, A sudah menerapkan cerita per scene, memberi character reference serta rasio/marking yang tetap, dan mengunci empat keputusan suara—ambience, music, hum, serta tanpa speech—sebelum menghabiskan ruang pada tools/look. Dibanding B, langkahnya lebih sedikit dan tidak memerlukan pemilihan node/model lokal; dibanding C, satu master approval lebih sederhana untuk diikuti. Nama tool, parameter input, durasi, resolusi, workflow editing, dan QC-nya konkret. Ini pilihan dengan dasar followability terkuat dari riset yang tersedia; belum ada bukti rank atau verdict yang menjamin kemenangan.
