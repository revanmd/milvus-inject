# Keamanan informasi, keamanan siber, dan proteksi privasi — Sistem manajemen keamanan informasi — Persyaratan

Information security, cybersecurity and privacy protection — Information security management systems — Requirements

# Daftar Isi

# Daftar Isi .

Prakata .

# Pendahuluan .

1 Ruang lingkup ...   
2 Acuan normatif .   
3 Istilah dan definisi .

# 4 Konteks organisasi .

4.1 Memahami organisasi dan konteksnya .   
4.2 Memahami kebutuhan dan ekspektasi dari pihak yang berkepentingan . .. 1   
4.3 Menentukan ruang lingkup sistem manajemen keamanan informasi . . 2   
4.4 Sistem manajemen keamanan informasi . . 2

# 5 Kepemimpinan .. 2

5.1 Kepemimpinan dan komitmen .. 2   
5.2 Kebijakan .. . 3   
5.3 Peran, tanggung jawab dan wewenang organisasional .. 3

# 6 Perencanaan . 4

6.1 Tindakan untuk menangani risiko dan peluang . 4   
6.2 Sasaran keamanan informasi dan perencanaan untuk mencapainya . 6   
6.3 Perencanaan perubahan... 6

# 7 Dukungan .. 6

7.1 Sumber daya ... 6   
7.2 Kompetensi .. 7   
7.3 Kesadaran . 7   
7.4 Komunikasi .. 7   
7.5 Informasi terdokumentasi ..

# 8 Operasi .. . 9

8.1 Perencanaan dan pengontrolan operasional . 9   
8.2 Asesmen risiko keamanan informasi .. . 9   
8.3 Penanganan risiko keamanan informasi . 9

# 9 Evaluasi kinerja... 9

9.1 Pemonitoran, pengukuran, analisis dan evaluasi . . 9   
9.2 Audit internal . 10   
9.3 Reviu manajemen .. 10

# 10 Peningkatan .. . 11

10.1 Peningkatan berkelanjutan ... 11

# SNI ISO/IEC 27001:2022

10.2 Ketidaksesuaian dan tindakan korektif . 11   
Lampiran A (normatif) Acuan kontrol keamanan informasi . 13   
Bibliografi . . 22

# Prakata

Standar Nasional Indonesia (SNI) ISO/IEC 27001:2022 dengan judul Keamanan informasi, keamanan siber dan proteksi privasi – Sistem manajemen keamanan informasi – Persyaratan, merupakan adopsi identik dari ISO/IEC 27001:2022, Information security, cybersecurity and privacy protection — Information security management system — Requirements, dengan metode terjemahan dua bahasa. Standar ini merupakan revisi dari SNI ISO/IEC 27001:2013, Teknologi informasi – Teknik keamanan – Sistem manajemen keamanan informasi – Persyaratan.

Standar ini disusun oleh Komite Teknis 35-04, Keamanan informasi, Keamanan Siber dan Perlindungan Privasi. Standar ini telah dibahas dan disetujui dalam rapat konsensus nasional di Depok pada tanggal 15 Februari 2023. Konsensus ini dihadiri oleh para pemangku kepentingan (stakeholder) terkait, yaitu perwakilan dari produsen, konsumen, pakar dan pemerintah. Standar ini telah melalui tahap jajak pendapat pada tanggal 24 Februari 2023 sampai dengan 10 Maret 2023 dengan hasil akhir disetujui menjadi SNI.

Terdapat beberapa standar ISO/IEC yang dijadikan sebagai acuan dalam standar ini telah diadopsi menjadi Standar Nasional Indonesia (SNI), yaitu:

1) ISO/IEC 27000:2018 Information Technology — Security techniques — Information security management systems — Overview and vocabulary yang telah diadopsi menjadi SNI ISO/IEC 27000:2018 Teknologi informasi — Teknik Keamanan — Sistem manajemen keamanan informasi — Gambaran umum dan kosakata (ISO/IEC 27000:2018, IDT, Eng).

2) ISO/IEC 27002:2022, Information security, cybersecurity and privacy protection — Information security controls, telah diadopsi secara identik menjadi SNI ISO/IEC 27002:2022 Keamanan informasi, keamanan siber dan proteksi privasi — Kontrol keamanan informasi (ISO/IEC 27002:2022, IDT).

3) ISO/IEC 27003:2017, Information technology — Security techniques — Information security management systems — Guidance, telah diadopsi secara identik menjadi SNI ISO/IEC 27003:2017 Teknologi informasi - Teknik keamanan - Sistem manajemen keamanan informasi - Panduan (ISO/IEC 27003:2017, IDT, Eng).

4) lSO/IEC 27004:2016, Information technology – Security techniques – Information security management – Measurement, telah diadopsi secara identik menjadi SNI ISO/IEC 27004:2016 Teknologi informasi - Teknik keamanan - Sistem manajemen keamanan informasi - Pemantauan, pengukuran, analisis dan evaluasi (ISO/IEC 27004:2016, IDT, Eng).

5) ISO/IEC 27005:2018, Information technology — Security techniques — Information security risk management, telah diadopsi secara identik menjadi SNI ISO/IEC 27005:2018 Teknologi informasi - Teknik keamanan - Manajemen risiko keamanan informasi (ISO/IEC 27005:2018, IDT, Eng).

6) ISO 31000:2018, Risk management — Guidelines, telah diadopsi secara identik menjadi SNI 8615:2018 ISO 31000:2018 Manajemen Risiko – Pedoman (ISO 31000:2018, IDT).

Edisi ketiga dari ISO/IEC 27001 ini menggantikan edisi kedua, yang telah direvisi secara teknis. Edisi ini juga menggabungkan Technical Corrigenda ISO/IEC 27001:2013/Cor 1:2014 dan ISO/IEC 27001:2013/Cor 2:2015.

Untuk satu kata yang sama, terjemahan yang digunakan dalam standar ini dapat berbeda dengan terjemahan yang digunakan dalam standar lain. Terjemahan yang berbeda tersebut antara lain:

applicable diterjemahkan menjadi “aplikabel”;   
confidentiality diterjemahkan menjadi “konfidensialitas”;   
impartiality diterjemahkan menjadi “imparsialitas”;   
omitted diterjemahkan menjadi “terhilangkan”;   
organizational diterjemahkan menjadi “organisasional”;   
overlooked diterjemahkan menjadi “terabaikan”.

Perubahan utamanya adalah sebagai berikut:

teks telah diselaraskan dengan struktur terharmonisasi untuk standar sistem manajemen dan ISO/IEC 27002:2022.

Perlu diperhatikan bahwa kemungkinan beberapa unsur dari dokumen standar ini dapat berupa hak paten. Badan Standardisasi Nasional tidak bertanggung jawab untuk pengidentifikasian salah satu atau seluruh hak paten yang ada.

Apabila pengguna menemukan keraguan dalam standar ini maka disarankan untuk melihat standar aslinya yaitu ISO/IEC 27001:2022(E) dan/atau dokumen terkait lain yang menyertainya.

# Pendahuluan

# 0.1 Umum

Dokumen ini dibuat untuk menyediakan persyaratan dalam menetapkan, mengimplementasikan, memelihara, dan meningkatkan secara berkelanjutan suatu sistem manajemen keamanan informasi. Adopsi dari suatu sistem manajemen keamanan informasi merupakan sebuah keputusan yang strategis dari sebuah organisasi. Penetapan dan implementasi sistem manajemen keamanan informasi dipengaruhi oleh kebutuhan dan sasaran organisasi, persyaratan keamanan, proses organisasional yang digunakan, serta ukuran dan struktur organisasi. Semua faktor yang mempengaruhi ini diharapkan akan berubah seiring waktu.

Sistem manajemen keamanan informasi menjaga konfidensialitas, integritas, dan availabilitas informasi dengan menerapkan proses manajemen risiko dan memberikan kepercayaan kepada pihak yang berkepentingan bahwa risiko telah dikelola secara memadai.

Merupakan hal penting bahwa sistem manajemen keamanan informasi menjadi bagian dari dan terintegrasi dengan proses organisasi dan struktur manajemen keseluruhan, serta bahwa keamanan informasi dipertimbangkan dalam desain dari proses, sistem informasi, dan kontrol. Diharapkan implementasi sistem manajemen keamanan informasi akan ditingkatkan berdasarkan kebutuhan organisasi.

Dokumen ini dapat digunakan oleh pihak internal dan eksternal untuk menilai kemampuan organisasi dalam memenuhi persyaratan keamanan informasi organisasi itu sendiri.

Urutan bagaimana persyaratan disajikan dalam dokumen ini tidak mencerminkan pentingnya persyaratan tersebut atau tidak menyiratkan bagaimana urutan persyaratan tersebut harus diimplementasikan. Daftar butir-butir dienumerasi hanya untuk tujuan rujukan.

ISO/IEC 27000 menjelaskan gambaran dan kosakata dalam sistem manajemen keamanan informasi, memberikan rujukan keluarga standar sistem manajemen keamanan informasi (termasuk ISO/IEC 27003[2], ISO/IEC 27004[3] dan ISO/IEC 27005[4]), dengan istilah dan definisi yang terkait.

# 0.2 Kompatibilitas dengan standar sistem manajemen

Dokumen ini menerapkan struktur tingkat-tinggi, judul sub-pasal identik, teks identik, istilah umum, dan definisi inti yang didefinisikan dalam Annex SL dari ISO/IEC Directives, Part 1, Consolidated ISO Supplement, dan oleh sebab itu memelihara kompatibilitas dengan standar sistem manajemen lainnya yang telah mengadopsi Annex SL.

Pendekatan umum yang didefinisikan dalam Annex SL ini akan berguna bagi organisasi yang memilih untuk mengoperasikan sistem manajemen tunggal yang memenuhi persyaratan dari dua atau lebih standar sistem manajemen.

# Keamanan informasi, keamanan siber dan proteksi privasi – Sistem manajemen keamanan informasi – Persyaratan

# 1 Ruang lingkup

Dokumen ini menentukan persyaratan untuk menetapkan, mengimplementasikan, memelihara dan secara berkelanjutan memperbaiki Sistem Manajemen Keamanan Informasi (SMKI) dalam konteks organisasi. Dokumen ini juga mencakup persyaratan untuk asesmen dan penanganan risiko keamanan informasi disesuaikan dengan kebutuhan organisasi. Persyaratan yang ditetapkan dalam dokumen ini bersifat generik dan dimaksudkan untuk dapat diterapkan pada semua organisasi, terlepas dari jenis, ukuran atau sifat organisasi. Setiap persyaratan yang ditentukan dalam Pasal 4 hingga 10 tidak dapat dikecualikan bila organisasi mengeklaim kesesuaian terhadap dokumen ini.

# 2 Acuan normatif

Dokumen berikut ini diacu dalam teks sedemikian rupa sehingga sebagian atau seluruh kontennya menjadi persyaratan dalam dokumen ini. Untuk acuan bertanggal, hanya berlaku edisi yang disebutkan. Untuk acuan tidak bertanggal, berlaku edisi terakhir dari dokumen acuan (termasuk setiap amandemen).

ISO/IEC 27000 Teknologi informasi – Teknik Keamanan – Sistem manajemen keamanan informasi – Gambaran umum dan kosakata

# 3 Istilah dan definisi

Untuk tujuan dokumen ini, berlaku istilah dan definisi yang diberikan dalam ISO/IEC 27000. ISO dan IEC memelihara basis data istilah untuk digunakan dalam standardisasi di alamat berikut:

— ISO Online Browsing Platform : tersedia di https://www.iso.org/obp — IEC Electropedia: tersedia di https://www.electropedia.org/

# 4 Konteks organisasi

# 4.1 Memahami organisasi dan konteksnya

Organisasi harus menentukan isu eksternal dan internal yang relevan dengan tujuannya dan yang mempengaruhi kemampuannya untuk mencapai manfaat yang diharapkan dari sistem manajemen keamanan informasi organisasi.

CATATAN Penentuan isu ini mengacu ke penetapan konteks eksternal dan internal dari organisasi yang dipertimbangkan dalam Pasal 5.4.1 dari ISO 31000:2018 [5].

4.2 Memahami kebutuhan dan ekspektasi dari pihak yang berkepentingan

Organisasi harus menentukan:

a) pihak yang berkepentingan yang relevan dengan sistem manajemen keamanan informasi;   
b) persyaratan yang relevan dari pihak yang berkepentingan tersebut;   
c) persyaratan yang mana yang akan ditangani melalui sistem manajemen keamanan informasi

CATATAN Persyaratan dari pihak yang berkepentingan tersebut dapat mencakup persyaratan legal dan regulatori serta obligasi kontraktual.

# 4.3 Menentukan ruang lingkup sistem manajemen keamanan informasi

Organisasi harus menentukan batasan dan aplikabilitas dari sistem manajemen keamanan informasi untuk menetapkan ruang lingkupnya.

Ketika menentukan ruang lingkup ini, organisasi harus mempertimbangkan:

a) isu eksternal dan internal seperti yang dimaksud pada 4.1;   
b) persyaratan seperti yang dimaksud pada 4.2; dan   
c) antarmuka dan dependensi antara aktivitas yang dilakukan oleh organisasi, dan aktivitas yang dilakukan oleh organisasi lain.

Ruang lingkup tersebut harus tersedia sebagai informasi yang terdokumentasi.

# 4.4 Sistem manajemen keamanan informasi

Organisasi harus menetapkan, mengimplementasikan, memelihara dan meningkatkan secara berkelanjutan sistem manajemen keamanan informasi, termasuk proses-proses yang diperlukan dan interaksinya, berdasarkan persyaratan pada dokumen ini.

# 5 Kepemimpinan

# 5.1 Kepemimpinan dan komitmen

Manajemen puncak harus menunjukkan kepemimpinan dan komitmen atas sistem manajemen keamanan informasi dengan cara:

a) memastikan kebijakan keamanan informasi dan sasaran keamanan informasi ditetapkan dan kompatibel dengan arah strategis organisasi;   
b) memastikan persyaratan sistem manajemen keamanan informasi terintegrasi ke dalam proses organisasi;   
c) memastikan tersedianya sumber daya yang dibutuhkan untuk sistem manajemen keamanan informasi;   
d) mengomunikasikan pentingnya manajemen keamanan informasi yang efektif dan kesesuaian dengan persyaratan sistem manajemen keamanan informasi;   
e) memastikan bahwa sistem manajemen keamanan informasi mencapai manfaat yang diintensikan;   
f) mengarahkan dan mendukung person-person untuk berkontribusi dalam efektivitas sistem manajemen keamanan informasi;   
g) mempromosikan peningkatan berkelanjutan; dan   
h) mendukung peran manajemen yang relevan lainnya untuk menunjukkan kepemimpinannya sebagaimana hal ini menjadi wilayah tanggung jawabnya.

CATATAN Yang dimaksud dengan "bisnis" dalam dokumen ini dapat diinterpretasikan secara luas dalam artian berbagai aktivitas yang menjadi inti dari tujuan dari keberadaan organisasi.

# 5.2 Kebijakan

Manajemen puncak harus menetapkan kebijakan keamanan informasi yang:

a) tepat dengan tujuan organisasi;   
b) mencakup sasaran keamanan informasi (lihat 6.2) atau menyediakan kerangka kerja untuk menetapkan sasaran keamanan informasi;   
c) mencakup komitmen untuk memenuhi persyaratan yang aplikabel terkait dengan keamanan informasi;   
d) mencakup komitmen untuk peningkatan berkelanjutan terhadap sistem manajemen keamanan informasi.

Kebijakan keamanan informasi harus:

a) tersedia sebagai informasi yang terdokumentasi; b) terkomunikasikan dalam organisasi; dan c) tersedia untuk pihak yang berkepentingan, jika tepat.

# 5.3 Peran, tanggung jawab dan wewenang organisasional

Manajemen puncak harus memastikan bahwa tanggung jawab dan wewenang untuk peranperan yang relevan dengan keamanan informasi telah ditugaskan dan dikomunikasikan dalam organisasi.

Manajemen puncak harus menugaskan tanggung jawab dan wewenang untuk:

a) memastikan bahwa sistem manajemen keamanan informasi sesuai dengan persyaratan dari dokumen ini;   
b) melaporkan kinerja sistem manajemen keamanan informasi kepada manajemen puncak.

CATATAN Manajemen puncak juga dapat menugaskan tanggung jawab dan wewenang untuk melaporkan kinerja sistem manajemen keamanan informasi dalam organisasi.

# 6 Perencanaan

# 6.1 Tindakan untuk menangani risiko dan peluang

# 6.1.1 Umum

Ketika merencanakan sistem manajemen keamanan informasi, organisasi harus mempertimbangkan isu yang dimaksud dalam 4.1 dan persyaratan yang dimaksud dalam 4.2 serta menentukan risiko dan peluang yang perlu ditangani untuk:

a) memastikan sistem manajemen keamanan informasi dapat mencapai manfaat yang diharapkan;   
b) mencegah, atau mengurangi, efek yang tidak diinginkan;   
c) mencapai peningkatan berkelanjutan.

Organisasi harus merencanakan:

d) tindakan untuk menangani risiko dan peluang; dan

e) bagaimana cara:

1) mengintegrasikan dan mengimplementasikan tindakan ke dalam proses sistem manajemen keamanan informasi; dan   
2) mengevaluasi efektivitas tindakan tersebut.

# 6.1.2 Asesmen risiko keamanan informasi

Organisasi harus mendefinisikan dan mengaplikasikan proses asesmen risiko keamanan informasi yang:

a) menetapkan dan memelihara kriteria risiko keamanan informasi yang meliputi:

1) kriteria akseptasi risiko; dan   
2) kriteria untuk melakukan asesmen risiko keamanan informasi;

b) memastikan bahwa asesmen risiko keamanan informasi yang berulang memberikan hasil yang konsisten, valid dan dapat dibandingkan;

c) mengidentifikasi risiko keamanan informasi:

1) mengaplikasikan proses asesmen risiko keamanan informasi untuk mengidentifikasi risiko yang terkait dengan hilangnya konfidensialitas, integritas dan availabilitas informasi dalam ruang lingkup sistem manajemen keamanan informasi; dan   
2) mengidentifikasi pemilik risiko;

d) menganalisis risiko keamanan informasi:

1) melakukan asesmen konsekuensi potensial yang akan dihasilkan jika risiko yang teridentifikasi pada 6.1.2 c) 1) terwujud;

2) melakukan asesmen kemungkinan realistis terjadinya risiko yang teridentifikasi pada 6.1.2 c) 1); dan   
3) menentukan level risiko;

e) mengevaluasi risiko keamanan informasi:

1) melakukan komparasi hasil dari analisis risiko dengan kriteria risiko yang ditetapkan pada 6.1.2 a); dan 2) memprioritaskan risiko yang telah dianalisis untuk penanganan risiko.

Organisasi harus menyimpan informasi yang terdokumentasi tentang proses asesmen risiko keamanan informasi.

# 6.1.3 Penanganan risiko keamanan informasi

Organisasi harus mendefinisikan dan mengaplikasikan proses penanganan risiko keamanan informasi untuk:

a) memilih opsi penanganan risiko keamanan informasi yang tepat, dengan mempertimbangkan hasil asesmen risiko;   
b) menentukan semua kontrol yang diperlukan untuk mengimplementasikan opsi penanganan risiko keamanan informasi yang dipilih; CATATAN 1 Organisasi dapat mendesain kontrol yang disyaratkan, atau mengidentifikasi kontrol dari sumber manapun.   
c) melakukan komparasi kontrol yang ditentukan pada 6.1.3 b) di atas kontrol dalam Lampiran A dan memverifikasi bahwa tidak ada kontrol yang diperlukan terhilangkan; CATATAN 2 Lampiran A berisi daftar kontrol keamanan informasi yang dimungkinkan. Pengguna dokumen ini diarahkan ke Lampiran A untuk memastikan bahwa ada kontrol keamanan informasi yang diperlukan terabaikan.

CATATAN 3 Kontrol keamanan informasi yang tercantum dalam Lampiran A tidak bersifat keseluruhan dan kontrol keamanan informasi dapat ditambahkan jika dibutuhkan.

d) menghasilkan Penyataan Aplikabilitas yang berisi:

kontrol yang diperlukan (lihat 6.1.3 b) dan c));   
justifikasi inklusinya;   
apakah kontrol yang diperlukan tersebut telah diimplementasikan atau tidak; dan justifikasi eksklusi dari kontrol Lampiran A;

e) memformulasi rencana penanganan risiko keamanan informasi; dan mendapatkan persetujuan pemilik risiko terhadap rencana penanganan risiko keamanan informasi dan akseptasi risiko keamanan informasi residual.

Organisasi harus menyimpan informasi yang terdokumentasi tentang proses penanganan risiko keamanan informasi.

CATATAN 4 Proses asesmen dan penanganan risiko keamanan informasi dalam dokumen ini selaras dengan prinsip dan pedoman umum yang tersedia dalam ISO 31000[5].

# 6.2 Sasaran keamanan informasi dan perencanaan untuk mencapainya

Organisasi harus menetapkan sasaran keamanan informasi pada fungsi dan level yang relevan.

Sasaran keamanan informasi harus:

a) konsisten dengan kebijakan keamanan informasi;   
b) dapat diukur (jika dapat dipraktikkan);   
c) mempertimbangkan persyaratan keamanan informasi yang dapat diaplikasikan, dan hasil dari asesmen risiko dan penanganan risiko;   
d) termonitorkan;   
e) terkomunikasikan;   
f) termutakhirkan dengan tepat;   
g) tersedia sebagai informasi terdokumentasi

Organisasi harus menyimpan informasi terdokumentasi mengenai sasaran keamanan informasi.

Ketika merencanakan bagaimana mencapai sasaran keamanan informasinya, organisasi harus menentukan:

h) apa yang akan dilakukan;   
i) sumber daya apa yang akan dipersyaratkan;   
j) siapa yang akan bertanggung jawab;   
k) kapan akan diselesaikan; dan l) bagaimana hasilnya akan dievaluasi.

# 6.3 Perencanaan perubahan

Ketika organisasi menentukan kebutuhan perubahan atas sistem manajemen keamanan informasi, perubahan tersebut harus dilakukan dengan cara yang terencana.

# 7 Dukungan

# 7.1 Sumber daya

Organisasi harus menentukan dan menyediakan sumber daya yang dibutuhkan untuk

penetapan, implementasi, pemeliharaan dan peningkatan berkelanjutan dari suatu sistem manajemen keamanan informasi.

# 7.2 Kompetensi

Organisasi harus:

a) menentukan kompetensi yang diperlukan untuk person yang melakukan pekerjaan yang di bawah kontrolnya yang mempengaruhi kinerja keamanan informasinya;   
b) memastikan bahwa person ini kompeten berdasarkan edukasi, pelatihan, atau pengalaman yang tepat;   
c) jika dapat diaplikasikan, mengambil tindakan untuk memperoleh kompetensi yang diperlukan, dan mengevaluasi efektivitas tindakan yang diambil; dan   
d) menyimpan informasi terdokumentasi yang tepat sebagai eviden dari kompetensi.

CATATAN Tindakan yang dapat diaplikasikan dapat meliputi, sebagai contoh: penyediaan pelatihan, mentoring, atau penugasan kembali karyawan yang ada; atau merekrut atau mengontrak person yang kompeten.

# 7.3 Kesadaran

Person yang bekerja di bawah kontrol organisasi harus memiliki kesadaran akan:

a) kebijakan keamanan informasi;   
b) kontribusi mereka terhadap efektivitas sistem manajemen keamanan informasi, termasuk keuntungan dari peningkatan kinerja keamanan informasi; dan   
c) implikasi dari ketidaksesuaian dengan persyaratan sistem manajemen keamanan informasi.

# 7.4 Komunikasi

Organisasi harus menentukan kebutuhan komunikasi internal dan eksternal yang relevan dengan sistem manajemen keamanan informasi yang mencakup:

a) apa yang dikomunikasikan; b) kapan dikomunikasikan; c) dengan siapa dikomunikasikan; d) bagaimana mengomunikasikan

# 7.5 Informasi terdokumentasi

# 7.5.1 Umum

Sistem manajemen keamanan informasi organisasi harus mencakup:

a) informasi terdokumentasi yang disyaratkan oleh dokumen ini; dan

b) informasi terdokumentasi yang ditentukan oleh organisasi sebagai sesuatu yang diperlukan untuk efektivitas dari sistem manajemen keamanan informasi.

CATATAN Keluasan informasi terdokumentasi untuk suatu sistem manajemen keamanan informasi dapat berbeda dari satu organisasi dengan organisasi yang lain karena:

1) ukuran organisasi dan jenis aktivitas, proses, produk dan layanannya;   
2) kompleksitas proses dan interaksinya; dan   
3) kompetensi dari person.

# 7.5.2 Pembuatan dan pemutakhiran

Ketika membuat dan memutakhirkan informasi terdokumentasi organisasi harus memastikan ketepatan:

a) identifikasi dan deskripsi (misal judul, tanggal, penulis, atau nomor acuan);   
b) format (misal bahasa, versi perangkat lunak, grafis) dan media (misal kertas, elektronik); dan   
c) reviu dan persetujuan untuk kecocokan dan kecukupan.

# 7.5.3 Pengontrolan informasi terdokumentasi

Informasi terdokumentasi yang disyaratkan oleh sistem manajemen keamanan informasi dan dokumen ini harus dikontrol untuk memastikan:

a) tersedia dan cocok untuk digunakan, di mana dan kapan dibutuhkan; dan b) cukup terproteksi (misal dari hilang konfidensialitas, penggunaan yang taklayak, atau hilangnya integritas).

Untuk kontrol informasi terdokumentasi, organisasi harus menangani aktivitas berikut, jika dapat diaplikasikan:

c) distribusi, akses, pengambilan dan penggunaan; d) penyimpanan dan preservasi, termasuk preservasi keterbacaan; e) pengontrolan dari perubahan, (misal kontrol versi); dan f) retensi dan disposisi.

Informasi terdokumentasi yang berasal dari eksternal, yang ditentukan oleh organisasi sebagai sesuatu yang diperlukan untuk perencanaan dan operasi dari sistem manajemen keamanan informasi, harus diidentifikasi dengan tepat dan dikontrol.

CATATAN Akses dapat berarti suatu keputusan terkait izin untuk melihat informasi terdokumentasi saja, atau izin dan otoritas untuk melihat dan mengubah informasi terdokumentasi, dll.

# 8.1 Perencanaan dan pengontrolan operasional

Organisasi harus merencanakan, mengimplementasi dan mengontrol proses yang dibutuhkan untuk memenuhi persyaratan, dan untuk mengimplementasikan tindakan yang ditentukan dalam Pasal 6, dengan:

— menetapkan kriteria untuk proses; — mengimplementasikan kontrol atas proses berdasarkan kriteria

Organisasi harus menyimpan informasi terdokumentasi sejauh yang diperlukan untuk memiliki keyakinan bahwa proses telah dilakukan seperti yang direncanakan.

Organisasi harus mengontrol perubahan yang direncanakan dan mereviu konsekuensi dari perubahan yang tidak diinginkan, mengambil tindakan untuk memitigasi efek buruk, sebagaimana diperlukan.

Organisasi harus memastikan bahwa proses, produk, atau layanan yang disediakan secara eksternal yang relevan terhadap sistem manajemen keamanan informasi telah dikontrol.

# 8.2 Asesmen risiko keamanan informasi

Organisasi harus melakukan asesmen risiko keamanan informasi pada interval terencana atau ketika perubahan signifikan diusulkan atau terjadi, dengan mempertimbangkan kriteria yang ditetapkan dalam 6.1.2 a).

Organisasi harus menyimpan informasi terdokumentasi dari hasil asesmen risiko keamanan informasi.

# 8.3 Penanganan risiko keamanan informasi

Organisasi harus mengimplementasikan rencana penanganan risiko keamanan informasi. Organisasi harus menyimpan informasi terdokumentasi hasil penanganan risiko keamanan informasi.

# 9 Evaluasi kinerja

# 9.1 Pemonitoran, pengukuran, analisis dan evaluasi

Organisasi harus menentukan:

a) apa yang perlu dimonitor dan diukur, termasuk proses dan dan kontrol keamanan informasi;   
b) metode untuk pemonitoran, pengukuran, analisis dan evaluasi, jika dapat diaplikasikan, untuk memastikan hasil yang valid. Metode yang dipilih sebaiknya memberikan hasil yang dapat dibandingkan dan dapat direproduksi untuk dapat dianggap valid.   
c) kapan pemonitoran dan pengukuran harus dilakukan;   
d) siapa yang harus memonitor dan mengukur;

# SNI ISO/IEC 27001:2022

e) kapan hasil dari pemonitoran dan pengukuran harus dianalisis dan dievaluasi; dan

f) siapa yang harus menganalisis dan mengevaluasi hasil tersebut.

Informasi terdokumentasi harus tersedia sebagai bukti dari hasil tersebut.

Organisasi harus mengevaluasi kinerja keamanan informasi dan efektivitas dari sistem manajemen keamanan informasi.

# 9.2 Audit internal

# 9.2.1 Umum

Organisasi harus melakukan audit internal pada interval terencana untuk menyediakan informasi apakah sistem manajemen keamanan informasi :

a) sesuai dengan

1) persyaratan organisasi sendiri untuk sistem manajemen keamanan informasinya;   
2) persyaratan dari dokumen ini;

b) diimplementasikan dan dipelihara secara efektif.

# 9.2.2 Program audit internal

Organisasi harus merencanakan, menetapkan, mengimplementasikan dan memelihara program audit, termasuk frekuensi, metodologi, tanggung jawab, persyaratan dan pelaporan perencanaan.

Ketika menetapkan program audit internal, organisasi harus mempertimbangkan pentingnya proses yang bersangkutan dan hasil audit sebelumnya;

Organisasi harus:

a) mendefinisikan kriteria audit dan ruang lingkup untuk setiap audit; b) memilih auditor dan melakukan audit yang menjamin objektivitas dan imparsialitas dari proses audit; c) memastikan bahwa hasil audit tersebut dilaporkan kepada manajemen yang relevan

Informasi terdokumentasi harus tersedia sebagai bukti dari implementasi program audit dan hasil audit.

# 9.3 Reviu manajemen

# 9.3.1 Umum

Manajemen puncak harus mereviu sistem manajemen keamanan informasi organisasi pada interval terencana untuk memastikan kecocokan, kecukupan dan efektivitas.

# 9.3.2 Masukan reviu manajemen

Reviu manajemen harus mencakup pertimbangan atas:

a) status tindakan dari reviu manajemen sebelumnya;   
b) perubahan dalam isu eksternal dan internal yang relevan dengan sistem manajemen keamanan informasi;   
c) perubahan dalam kebutuhan dan ekspektasi dari pihak yang berkepentingan yang relevan dengan sistem manajemen keamanan informasi;   
d) umpan balik dari kinerja keamanan informasi, termasuk tren dalam hal: 1) ketidaksesuaian dan tindakan korektif; 2) hasil pemonitoran dan pengukuran; 3) hasil audit; dan 4) pemenuhan terhadap sasaran keamanan informasi;   
e) umpan balik dari pihak yang berkepentingan;   
f) hasil asesmen risiko dan status rencana penanganan risiko;   
g) peluang untuk peningkatan berkelanjutan.

# 9.3.3 Hasil reviu manajemen

Hasil dari reviu manajemen harus mencakup keputusan yang berkaitan dengan peluang peningkatan berkelanjutan dan setiap kebutuhan untuk perubahan atas sistem manajemen keamanan informasi.

Organisasi harus menyimpan informasi terdokumentasi sebagai bukti hasil reviu manajemen.

# 10 Peningkatan

# 10.1 Peningkatan berkelanjutan

Organisasi harus secara berkelanjutan meningkatkan kecocokan, kecukupan dan efektivitas dari sistem manajemen keamanan informasi.

# 10.2 Ketidaksesuaian dan tindakan korektif

Jika terjadi ketidaksesuaian, organisasi harus:

a) bereaksi terhadap ketidaksesuaian, dan jika dapat diaplikasikan:

1) mengambil tindakan untuk mengontrol dan mengoreksinya;   
2) menangani konsekuensinya;

# SNI ISO/IEC 27001:2022

b) mengevaluasi kebutuhan tindakan untuk mengeliminasi penyebab ketidaksesuaian, agar hal itu tidak terulang atau terjadi di tempat lain, dengan:

1) mereviu ketidaksesuaian;   
2) menentukan penyebab ketidaksesuaian; dan   
3) menentukan apakah ada ketidaksesuaian serupa, atau berpotensi terjadi;

c) mengimplementasikan tindakan apapun yang diperlukan;

d) mereviu efektivitas tindakan korektif apapun yang diambil; dan

e) membuat perubahan pada sistem manajemen keamanan informasi, jika diperlukan.

Tindakan korektif harus tepat dengan efek dari ketidaksesuaian yang ditemui.

Organisasi harus menyimpan informasi terdokumentasi sebagai bukti dari:

f) sifat dari ketidaksesuaian dan setiap tindakan berikutnya yang diambil, dan g) hasil dari setiap tindakan korektif.

# Lampiran A (normatif) Acuan kontrol keamanan informasi

Kontrol keamanan informasi yang tercantum dalam Tabel A.1 secara langsung diturunkan dari dan selaras dengan yang tercantum dalam ISO/IEC 27002:2022 [1], Pasal 5 hingga 8, dan harus digunakan dalam konteks dengan Pasal 6.1.3.

Tabel A.1 — Kontrol keamanan informasi   
![](images/da0ee36d057a830e192d38adb3eeff6889f35fccba4de90cf542da0d57df64bb.jpg)

![](images/7e730862bd1da1f2c082bd3a1f637645b4d4ce3c6c86948eb9d43000e98eb6df.jpg)

![](images/4c768ecf8f9f44140e2c1e1e35e656d51fb5237b7beb4da7f5238ee99184972d.jpg)

![](images/4b50d000beec5662f68326a9c0f32815a9e4643108cb2d9a84f82c30c23c7d14.jpg)

![](images/14096df2f046cb1bcfe13dd1de8d54c362fd9e0a838404cf8b9b09ee66500b3b.jpg)

![](images/389f0c855fd4c242c67db1c9483101520ce0e5bede128d5f113c411c9885d47f.jpg)

![](images/a5b85b16f13fdb1c8d05a1ed2bbb8dcf33d4387543d7e3b09b698334818be4df.jpg)

![](images/661d0bde773febfc006a6a1c5e81290e743cb2acb1da82561a1c998bbf609265.jpg)

![](images/731e49d041664e835690b911a826282972d798d92a3e6067a7bd0715ed09c95b.jpg)

# Bibliografi

[1] ISO/IEC 27002:2022, Information security, cybersecurity and privacy protection — Information security controls

ISO/IEC 27003, Information technology — Security techniques — Information security management systems — Guidance

ISO/IEC 27004, Information technology — Security techniques — Information security management — Monitoring, measurement, analysis and evaluation

ISO/IEC/DIS 27005, Information security, cybersecurity and privacy protection — Guidance on managing information security risks

[5] ISO 31000:2018, Risk management — Guidelines

[6] ISO/IEC Directives, Part 1, Consolidated ISO Supplement – Procedures specific to ISO, 2012

# Information security, cybersecurity and privacy protection — Information security management system — Requirements

# 1 Scope

This document specifies the requirements for establishing, implementing, maintaining and continually improving an information security management system within the context of the organization. This document also includes requirements for the assessment and treatment of information security risks tailored to the needs of the organization. The requirements set out in this document are generic and are intended to be applicable to all organizations, regardless of type, size or nature. Excluding any of the requirements specified in Clauses 4 to 10 is not acceptable when an organization claims conformity to this document.

# 2 Normative references

The following documents are referred to in the text in such a way that some or all of their content constitutes requirements of this document. For dated references, only the edition cited applies. For undated references, the latest edition of the referenced document (including any amendments) applies.

ISO/IEC 27000, Information technology — Security techniques — Information security management systems — Overview and vocabulary

# 3 Terms and definitions

For the purposes of this document, the terms and definitions given in ISO/IEC 27000 apply. ISO and IEC maintain terminology databases for use in standardization at the following addresses:

ISO Online browsing platform: available at https://www.iso.org/obp IEC Electropedia: available at https://www.electropedia.org/

# 4 Context of the organization

# 4.1 Understanding the organization and its context

The organization shall determine external and internal issues that are relevant to its purpose and that affect its ability to achieve the intended outcome(s) of its information security management system.

NOTE Determining these issues refers to establishing the external and internal context of the organization considered in Clause 5.4.1 of ISO 31000:2018[5].

# 4.2 Understanding the needs and expectations of interested parties

The organization shall determine:

a) interested parties that are relevant to the information security management system;

# SNI ISO/IEC 27001:2022

b) the relevant requirements of these interested parties;   
c) which of these requirements will be addressed through the information security management system.

NOTE The requirements of interested parties can include legal and regulatory requirements and contractual obligations.

# 4.3 Determining the scope of the information security management system

The organization shall determine the boundaries and applicability of the information security management system to establish its scope.

When determining this scope, the organization shall consider:

a) the external and internal issues referred to in 4.1;   
b) the requirements referred to in 4.2;   
c) interfaces and dependencies between activities performed by the organization, and those that are performed by other organizations.

The scope shall be available as documented information.

# 4.4 Information security management system

The organization shall establish, implement, maintain and continually improve an information security management system, including the processes needed and their interactions, in accordance with the requirements of this document.

# 5 Leadership

# 5.1 Leadership and commitment

Top management shall demonstrate leadership and commitment with respect to the information security management system by:

a) ensuring the information security policy and the information security objectives are established and are compatible with the strategic direction of the organization;   
b) ensuring the integration of the information security management system requirements into the organization’s processes;   
c) ensuring that the resources needed for the information security management system are available;   
d) communicating the importance of effective information security management and of conforming to the information security management system requirements;   
e) ensuring that the information security management system achieves its intended outcome(s);   
f) directing and supporting persons to contribute to the effectiveness of the information security management system;   
g) promoting continual improvement; and   
h) supporting other relevant management roles to demonstrate their leadership as it applies to their areas of responsibility.

NOTE Reference to “business” in this document can be interpreted broadly to mean those activities that are core to the purposes of the organization’s existence.

# 5.2 Policy

Top management shall establish an information security policy that:

a) is appropriate to the purpose of the organization;   
b) includes information security objectives (see 6.2) or provides the framework for setting information security objectives;   
c) includes a commitment to satisfy applicable requirements related to information security;   
d) includes a commitment to continual improvement of the information security management system.

The information security policy shall:

a) be available as documented information;   
b) be communicated within the organization;   
c) be available to interested parties, as appropriate.

# 5.3 Organizational roles, responsibilities and authorities

Top management shall ensure that the responsibilities and authorities for roles relevant to information security are assigned and communicated within the organization.

Top management shall assign the responsibility and authority for:

a) ensuring that the information security management system conforms to the requirements of this document;   
b) reporting on the performance of the information security management system to top management.

NOTE Top management can also assign responsibilities and authorities for reporting performance of the information security management system within the organization.

# 6 Planning

# 6.1 Actions to address risks and opportunities

# 6.1.1 General

When planning for the information security management system, the organization shall consider the issues referred to in 4.1 and the requirements referred to in 4.2 and determine the risks and opportunities that need to be addressed to:

a) ensure the information security management system can achieve its intended outcome(s);   
b) prevent, or reduce, undesired effects;   
c) achieve continual improvement.

The organization shall plan:

a) actions to address these risks and opportunities; and   
b) how to 1) integrate and implement the actions into its information security management system processes; and 2) evaluate the effectiveness of these actions.

# 6.1.2 Information security risk assessment

The organization shall define and apply an information security risk assessment process that:

a) establishes and maintains information security risk criteria that include:

1) the risk acceptance criteria; and   
2) criteria for performing information security risk assessments;

b) ensures that repeated information security risk assessments produce consistent, valid and comparable results;

c) identifies the information security risks:

1) apply the information security risk assessment process to identify risks associated with the loss of confidentiality, integrity and availability for information within the scope of the information security management system; and   
2) identify the risk owners;

d) analyses the information security risks:

1) assess the potential consequences that would result if the risks identified in 6.1.2 c) 1) were to materialize;   
2) assess the realistic likelihood of the occurrence of the risks identified in 6.1.2 c) 1); and   
3) determine the levels of risk;

e) evaluates the information security risks:

1) compare the results of risk analysis with the risk criteria established in 6.1.2 a); and

2) prioritize the analysed risks for risk treatment.

The organization shall retain documented information about the information security risk assessment process.

# 6.1.3 Information security risk treatment

The organization shall define and apply an information security risk treatment process to:

NOTE 1 Organizations can design controls as required, or identify them from any source.

c) compare the controls determined in 6.1.3 b) above with those in Annex A and verify that no necessary controls have been omitted;

NOTE 2 Annex A contains a list of possible information security controls. Users of this document are directed to Annex A to ensure that no necessary information security controls are overlooked.

NOTE 3 The information security controls listed in Annex A are not exhaustive and additional information security controls can be included if needed.

d) produce a Statement of Applicability that contains:

the necessary controls (see 6.1.3 b) and c)); justification for their inclusion; whether the necessary controls are implemented or not; and the justification for excluding any of the Annex A controls.

e) formulate an information security risk treatment plan; and f) obtain risk owners’ approval of the information security risk treatment plan and acceptance of the residual information security risks.

The organization shall retain documented information about the information security risk treatment process.

NOTE 4 The information security risk assessment and treatment process in this document aligns with the principles and generic guidelines provided in ISO 31000[5].

# 6.2 Information security objectives and planning to achieve them

The organization shall establish information security objectives at relevant functions and levels. The information security objectives shall:

a) be consistent with the information security policy;   
b) be measurable (if practicable); c) take into account applicable information security requirements, and results from risk assessment and risk treatment;   
d) be monitored;   
e) be communicated;   
f) be updated as appropriate;   
g) be available as documented information.

The organization shall retain documented information on the information security objectives. When planning how to achieve its information security objectives, the organization shall determine:

a) what will be done;   
b) what resources will be required;   
c) who will be responsible;   
d) when it will be completed; and e) how the results will be evaluated.

# 6.3 Planning of changes

When the organization determines the need for changes to the information security management system, the changes shall be carried out in a planned manner.

# 7 Support

# 7.1 Resources

The organization shall determine and provide the resources needed for the establishment, implementation, maintenance and continual improvement of the information security management system.

# 7.2 Competence

The organization shall:

a) determine the necessary competence of person(s) doing work under its control that affects its information security performance;   
b) ensure that these persons are competent on the basis of appropriate education, training, or experience;   
c) where applicable, take actions to acquire the necessary competence, and evaluate the effectiveness of the actions taken; and   
d) retain appropriate documented information as evidence of competence.

NOTE Applicable actions can include, for example: the provision of training to, the mentoring of, or the re-assignment of current employees; or the hiring or contracting of competent persons.

# 7.3 Awareness

Persons doing work under the organization’s control shall be aware of:

a) the information security policy;   
b) their contribution to the effectiveness of the information security management system, including the benefits of improved information security performance; and   
c) the implications of not conforming with the information security management system requirements.

# 7.4 Communication

The organization shall determine the need for internal and external communications relevant to the information and security management system including:

a) on what to communicate;   
b) when to communicate;   
c) with whom to communicate;   
d) how to communicate.

# 7.5 Documented information

# 7.5.1 General

The organization’s information security management system shall include:

a) documented information required by this document; and   
b) documented information determined by the organization as being necessary for the effectiveness of the information security management system.

NOTE The extent of documented information for an information security management system can differ from one organization to another due to:

1) the size of organization and its type of activities, processes, products and services;   
2) the complexity of processes and their interactions; and   
3) the competence of persons.

# 7.5.2 Creating and updating

When creating and updating documented information the organization shall ensure appropriate:

a) identification and description (e.g. a title, date, author, or reference number); b) format (e.g. language, software version, graphics) and media (e.g. paper, electronic); and

c) review and approval for suitability and adequacy.

# 7.5.3 Control of documented information

Documented information required by the information security management system and by this document shall be controlled to ensure:

a) it is available and suitable for use, where and when it is needed; and b) it is adequately protected (e.g. from loss of confidentiality, improper use, or loss of integrity).

For the control of documented information, the organization shall address the following activities, as applicable:

a) distribution, access, retrieval and use;   
b) storage and preservation, including the preservation of legibility; c) control of changes (e.g. version control); and   
d) retention and disposition.

Documented information of external origin, determined by the organization to be necessary for the planning and operation of the information security management system, shall be identified as appropriate, and controlled.

NOTE Access can imply a decision regarding the permission to view the documented information only, or the permission and authority to view and change the documented information, etc.

# 8 Operation

# 8.1 Operational planning and control

The organization shall plan, implement and control the processes needed to meet requirements, and to implement the actions determined in Clause 6, by:

establishing criteria for the processes;   
implementing control of the processes in accordance with the criteria.

Documented information shall be available to the extent necessary to have confidence that the processes have been carried out as planned.

The organization shall control planned changes and review the consequences of unintended changes, taking action to mitigate any adverse effects, as necessary.

The organization shall ensure that externally provided processes, products or services that are relevant to the information security management system are controlled.

# 8.2 Information security risk assessment

The organization shall perform information security risk assessments at planned intervals or when significant changes are proposed or occur, taking account of the criteria established in 6.1.2 a).

The organization shall retain documented information of the results of the information security risk assessments.

# 8.3 Information security risk treatment

The organization shall implement the information security risk treatment plan.

The organization shall retain documented information of the results of the information security risk treatment.

# 9 Performance evaluation

# 9.1 Monitoring, measurement, analysis and evaluation

The organization shall determine:

a) what needs to be monitored and measured, including information security processes and controls;   
b) the methods for monitoring, measurement, analysis and evaluation, as applicable, to ensure valid results. The methods selected should produce comparable and reproducible results to be considered valid;   
c) when the monitoring and measuring shall be performed;   
d) who shall monitor and measure;   
e) when the results from monitoring and measurement shall be analysed and evaluated;   
f) who shall analyse and evaluate these results.

Documented information shall be available as evidence of the results.

The organization shall evaluate the information security performance and the effectiveness of the information security management system.

# 9.2 Internal audit

# 9.2.1 General

The organization shall conduct internal audits at planned intervals to provide information on whether the information security management system:

a) conforms to 1) the organization’s own requirements for its information security management system;

2) the requirements of this document;

b) is effectively implemented and maintained.

# 9.2.2 Internal audit programme

The organization shall plan, establish, implement and maintain an audit programme(s), including the frequency, methods, responsibilities, planning requirements and reporting.

When establishing the internal audit programme(s), the organization shall consider the importance of the processes concerned and the results of previous audits.

The organization shall:

a) define the audit criteria and scope for each audit;   
b) select auditors and conduct audits that ensure objectivity and the impartiality of the audit process;   
c) ensure that the results of the audits are reported to relevant management;

Documented information shall be available as evidence of the implementation of the audit programme(s) and the audit results.

# 9.3 Management review

# 9.3.1 General

Top management shall review the organization's information security management system at planned intervals to ensure its continuing suitability, adequacy and effectiveness.

# 9.3.2 Management review inputs

The management review shall include consideration of:

a) the status of actions from previous management reviews;   
b) changes in external and internal issues that are relevant to the information security management system;   
c) changes in needs and expectations of interested parties that are relevant to the information security management system;   
d) feedback on the information security performance, including trends in:

1) nonconformities and corrective actions;   
2) monitoring and measurement results;   
3) audit results;   
4) fulfilment of information security objectives;

e) feedback from interested parties;

f) results of risk assessment and status of risk treatment plan;   
g) opportunities for continual improvement.

# 9.3.3 Management review results

The results of the management review shall include decisions related to continual improvement opportunities and any needs for changes to the information security management system.

Documented information shall be available as evidence of the results of management reviews.

# 10 Improvement

# 10.1 Continual improvement

The organization shall continually improve the suitability, adequacy and effectiveness of the information security management system.

# 10.2 Nonconformity and corrective action

When a nonconformity occurs, the organization shall:

a) react to the nonconformity, and as applicable:

1) take action to control and correct it;   
2) deal with the consequences;

b) evaluate the need for action to eliminate the causes of nonconformity, in order that it does not recur or occur elsewhere, by:

1) reviewing the nonconformity;   
2) determining the causes of the nonconformity; and   
3) determining if similar nonconformities exist, or could potentially occur;

c) implement any action needed; d) review the effectiveness of any corrective action taken; and e) make changes to the information security management system, if necessary.

Corrective actions shall be appropriate to the effects of the nonconformities encountered. Documented information shall be available as evidence of:

f) the nature of the nonconformities and any subsequent actions taken, g) the results of any corrective action.

# Annex A (normative) Information security controls reference

The information security controls listed in Table A.1 are directly derived from and aligned with those listed in ISO/IEC 27002:2022[1], Clauses 5 to 8, and shall be used in context with 6.1.3.

Table A.1 — Information security controls   
![](images/db674ec3c05df381eede0e1db25713c31e92a41391ef6906cd341471b9ad7b4f.jpg)

![](images/9dc6c64e995798297ecbe14ba97badff09509b65b1382ff9530a1dc355d4ece3.jpg)

![](images/0717cb8e2417da182f730f0c5372947078210def8042af7e87b203c528a526fb.jpg)

![](images/b3d1152ca201ce30e4cc6eade3532efc232950d0df43e28d7b5e5ee551d2c52f.jpg)

![](images/6e975e034ac7886223800423edefc154c1441a6b681f43dbef10c06b63c5180c.jpg)

![](images/3963319c2b2197ddc4598d9985eac01414623339faad6bb9a60716e49add953c.jpg)

![](images/1031681e8aa8bc866f3747e9f8cb1333f011fd4d9c9c6e1ba0eb133a6ffa034f.jpg)

![](images/273fc9cc1a2a3d0951f3990b75df7afef90324b46426185a0b95c6f799574c9e.jpg)

![](images/fdbb2c8c41d12ced118c497a181775712b986a8f502e76ae0f0d4d971776e4fd.jpg)

# Bibliography

[1] ISO/IEC 27002:2022, Information security, cybersecurity and privacy protection — Information security controls

ISO/IEC 27003, Information technology — Security techniques — Information security management systems — Guidance

ISO/IEC 27004, Information technology — Security techniques — Information security management — Monitoring, measurement, analysis and evaluation

ISO/IEC 27005, Information security, cybersecurity and privacy protection — Guidance on managing information security risks

[5] ISO 31000:2018, Risk management — Guidelines

# Informasi pendukung terkait perumus standar

# [1] Komtek perumus SNI

Komite Teknis 35-04 Keamanan Informasi, Keamanan Siber, dan Perlindungan Privasi

# [2] Susunan keanggotaan Komtek perumus SNI Tahun 2023

Ketua : Soetedjo Joewono   
Sekretaris: Agus Prasetyo   
Anggota : 1. Hendri Sasmita Yudha 2. Pedro Libratu Putu Wirya 3. Zaenal Arifin 4. Anwar Siregar 5. Wisnoe Prasetyo Pribadi 6. Bisyron Wahyudi 7. Satriyo Wibowo 8. Sarwono Sutikno 9. Chandra Yulistia 10. Pratama Dahlian Persadha 11. Sugi Guritman 12. Bety Hayat Susanti 13. Sari Agustini Hafman

# [3] Konseptor rancangan SNI Tahun 2022

Gugus Kerja I – Komtek 35-04:   
Ketua : Chandra Yulistia   
Anggota : 1. Zaenal Arifin 2. Satriyo Wibowo 3. Harun Al Rasyid 4. Obrina Chandra 5. Mahendra Yudhistira 6. Magdalena Christine

# [4] Sekretariat pengelola Komtek perumus SNI

Direktorat Kebijakan Teknologi Keamanan Siber dan Sandi Badan Siber dan Sandi Negara (BSSN)