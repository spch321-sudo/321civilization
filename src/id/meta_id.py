# -*- coding: utf-8 -*-
# Versi bahasa Indonesia: nama zaman dan jalur peradaban. ERAS[n] = (nama, tahun, satu kalimat, poros keselamatan, peradaban manusia, sorotan karya Allah); LINES[n] = (nama, tonggak, tema rohani)
ERAS = {
 1: ('Pada Mulanya', 'Kejadian 1–11', 'Allah menciptakan dan memercayakan bumi kepada manusia; manusia jatuh, dan Allah tetap menunjukkan anugerah.', 'Penciptaan, kejatuhan, air bah, Babel', 'Bertani, beternak, musik, perunggu, dan besi', 'Anugerah memelihara umat manusia'),
 2: ('Para Bapa Leluhur dan Peradaban-Peradaban Pertama', 'sekitar 3500–1500 SM', 'Manusia membangun peradaban di tepi sungai-sungai besar; Allah memanggil satu orang untuk memberkati semua bangsa.', 'Panggilan Abraham; Yusuf memerintah Mesir', 'Tulisan, roda, piramida, kitab hukum', 'Janji berkat bagi semua bangsa'),
 3: ('Keluaran dan Hukum Taurat', 'sekitar 1500–1050 SM', 'Allah menebus satu umat dan menyuruh firman-Nya dituliskan.', 'Keluaran, perjanjian di Sinai, para hakim', 'Abjad, pengolahan besi, tulang ramalan', 'Allah memberikan hukum dan menuliskan firman-Nya'),
 4: ('Raja-Raja dan Nabi-Nabi', 'sekitar 1050–586 SM', 'Allah mengikat perjanjian dengan Daud; para nabi menunjuk kepada Raja yang akan datang.', 'Daud, Bait Allah, para nabi', 'Abjad menyebar; terowongan Hizkia; tata upacara dan musik Zhou', 'Nubuat-nubuat tentang Mesias'),
 5: ('Pembuangan dan Persiapan', '586–5 SM', 'Umat Allah tercerai-berai, dan dunia sedang dipersiapkan.', 'Pembuangan, kepulangan, Septuaginta', 'Filsafat dan ilmu pengetahuan Yunani, Konfusius, jalan raya Romawi, Jalur Sutra', 'Bahasa dan jalan dipersiapkan bagi Injil'),
 6: ('Kristus dan Gereja Mula-Mula', 'sekitar 5 SM–313 M', 'Ketika hari penggenapan tiba, Allah mengutus Anak-Nya; gereja bertumbuh di tengah penganiayaan.', 'Inkarnasi, salib, kebangkitan, Pentakosta', 'Teknik bangunan Romawi, kodeks, kertas', 'Hari penggenapan'),
 7: ('Kekaisaran dan Iman', '313–1000', 'Kekaisaran bangkit dan runtuh; Allah memelihara firman-Nya dan gereja-Nya.', 'Konsili-konsili, biara-biara, Gereja Timur di Tiongkok', 'Naskah-naskah terpelihara, ilmu pengetahuan Arab, angka India dan nol', 'Kebenaran terjaga melewati tahun-tahun yang gelap'),
 8: ('Abad Pertengahan', '1000–1453', 'Universitas dan katedral berdiri; benih pembaruan ditaburkan.', 'Gerakan-gerakan pembaruan; para perintis Reformasi', 'Universitas, huruf cetak lepas, kompas, jam mekanis', 'Alat-alat disiapkan bagi Reformasi'),
 9: ('Reformasi dan Zaman Pelayaran', '1453–1650', 'Alkitab kembali kepada orang banyak, dan dunia terhubung menjadi satu.', 'Reformasi, penerjemahan Alkitab, misi', 'Mesin cetak Gutenberg, Kopernikus, Galileo', 'Alkitab kembali ke tangan orang banyak'),
 10: ('Ilmu Pengetahuan dan Kebangunan Rohani', '1650–1800', 'Manusia menyelidiki hukum-hukum alam; Roh Kudus memperbarui hati.', 'Pietisme, kebangunan rohani Metodis', 'Mekanika Newton, mesin uap, vaksinasi', 'Kebangunan rohani memperbarui masyarakat'),
 11: ('Industri dan Misi', '1800–1914', 'Mesin mengubah dunia; Injil sampai ke ujung bumi.', 'Abad besar misi; penghapusan perbudakan', 'Kereta api, telegraf, lampu listrik, mikrobiologi', 'Injil sampai ke ujung bumi'),
 12: ('Zaman Global dan Pengharapan Kita', '1914 sampai sekarang', 'Kuasa manusia lebih besar daripada sebelumnya, dan demikian pula kebutuhannya. Tuhan akan datang kembali.', 'Penerjemahan Alkitab, gereja sedunia, pengharapan akan kedatangan Kristus kembali', 'Penerbangan, komputer, internet, antariksa, gen, kecerdasan buatan', 'Misi dan berjaga-jaga'),
}
LINES = {
 1: ('Tulisan dan Komunikasi', 'Tulisan paku, abjad, kertas, percetakan, internet', 'Firman dan kata-kata'),
 2: ('Astronomi dan Penanggalan', 'Penanggalan, Kopernikus, teleskop, teleskop antariksa', 'Langit menceritakan kemuliaan Allah'),
 3: ('Matematika', 'Berhitung, geometri, nol, kalkulus', 'Keteraturan ciptaan'),
 4: ('Fisika dan Kimia', 'Tuas, mekanika, elektromagnetisme, atom', 'Segala sesuatu ditopang bersama-sama dalam Dia'),
 5: ('Kehidupan dan Pengobatan', 'Tanaman obat, rumah sakit, vaksin, antibiotik, gen', 'Belas kasihan dan kesembuhan'),
 6: ('Pertanian dan Pangan', 'Mengolah tanah, pengairan, pergiliran tanaman, Revolusi Hijau', 'Makanan kami yang secukupnya'),
 7: ('Energi dan Mesin', 'Api, kincir air, uap, listrik, tenaga nuklir', 'Kuasa dan penguasaan diri'),
 8: ('Perhubungan dan Laut', 'Roda, jalan raya, kompas, kereta api, pesawat terbang', 'Pergilah ke seluruh dunia'),
 9: ('Bangunan dan Kota', 'Piramida, Bait Allah, katedral, gedung pencakar langit', 'Babel dan rumah Allah'),
 10: ('Seni dan Musik', 'Mazmur, notasi musik, Bach, Handel', 'Penyembahan dan keindahan'),
 11: ('Hukum dan Keadilan', 'Sepuluh Perintah Allah, kitab hukum, hak asasi manusia, penghapusan perbudakan', 'Keadilan dan belas kasihan'),
 12: ('Pendidikan dan Pembelajaran', 'Sinagoge, akademi, universitas, sekolah Minggu, sekolah bagi anak perempuan', 'Takut akan TUHAN adalah permulaan hikmat'),
}
