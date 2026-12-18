"""Small, editable lexicons for the transparent language-ratio check.
Extend freely; words in BOTH sets are treated as ambiguous and excluded."""

EN = set("""
the a an and or but if so because of to in on at for with from by about as into than then that this these those
is are was were be been being am do does did done have has had will would can could should may might must not no yes
i me my mine you your we our he she it its they them their what which who whom when where why how all any some more most
other such only own same too very just also even still here there now ever never always really actually literally
honestly basically kinda gonna wanna gotta like love hate want need think know feel see look find get got make take go
going come say tell ask try use work call live living life home house place area green nice good bad great best better
worse worth buy price cheap expensive affordable real first last next new old big small long short high low right wrong
true false people person friend friends date dating match filter filters university college alumni campus graduate
degree background profile app apps chat message swipe red flag vibes vibe type preference preferences picky smart
smarter wisely tool tools debt loan loans borrow borrowing money budget income salary monthly payment installment
interest rate cashflow emergency fund savings save spend spending before after again while during between without
within over under up down out off around every each many much few little one two three thing things something
anything everything nothing someone anyone everyone ones part fun lot lots maybe probably definitely totally
honest opinion unpopular hot take question questions answer answers join comment comments reply tag tags curious
curious wondering wonder guess guys girls girl guy man woman men women single relationship relationships partner
future career job jobs professional professionals young student students alumni graduates abroad local ugly
cute funny weird crazy wild serious simple easy hard difficult different similar mean means meant
means seems seem looks looking feels feeling thinking wanting needing trying using talking talk
let lets let's don't doesn't didn't isn't aren't wasn't can't won't i'm i've i'd it's that's there's what's
yeah okay ok well so then though although however anyway btw fyi imo tbh ngl
safe comfy cozy quiet peaceful modern premium location neighborhood neighbourhood living space spaces
moving move choose choice choices chose pick picks decide decision decisions plan plans planning
borrowed borrower interest fee fees admin tenor term terms productive consumptive balance balanced
""".split())

ID = set("""
yang dan di ke dari untuk dengan pada dalam ini itu adalah ada tidak nggak ga gak enggak engga bukan belum sudah udah
sih deh dong kok lah kan aja saja banget bgt gue gua lo lu kamu kau aku saya kita kami kalian mereka dia ia
jadi tapi tetapi atau karena kalau kalo kalau supaya agar biar bisa harus mau pengen ingin perlu boleh masih lagi
juga cuma hanya lebih paling sangat terlalu cukup semua banyak beberapa setiap sama beda bedanya apa siapa kapan
dimana kenapa gimana bagaimana berapa mana kayak seperti kaya emang memang beneran serius sekarang nanti kemarin
hari tahun bulan orang rumah tinggal tinggalin cari nyari lihat liat tahu tau baru lama bagus enak hijau kawasan
lingkungan harga mahal murah pinjaman utang hutang cicilan bunga tenor pendapatan gaji uang duit keuangan bayar
kuliah kampus jurusan kerja pasangan cowok cewek pacar jodoh ketemu temen teman nemu nemuin ngobrol nanya tanya
jawab pilih pilihan ya yuk yaudah terus trus soalnya padahal walau meski ternyata ngerasa rasa penasaran
tuh nih lho loh nah wah duh eh ih hah hmm iya enggak sebenernya sebenarnya kadang sering jarang selalu pernah
lagian apalagi mending mendingan malah malahan bikin bikinan bukannya kenapa biasanya biasa umumnya
dulu dulunya nanti besok tadi barusan lama lamanya cepat cepet pelan pelan-pelan
satu dua tiga empat lima kedua pertama terakhir
punya milik buat bagi oleh kepada tentang soal mengenai antara hingga sampai sejak selama setelah sebelum
tanpa lewat melalui bahwa sehingga maka namun sedangkan walaupun meskipun jika bila
mereka kalian kamu-kamu dong sih nih
kasih kasi ngasih dikasih diajak ngajak ikut ikutan bareng sendiri sendirian
belajar ngerti mengerti paham ngerasain merasa percaya yakin takut khawatir cemas
pakai pake dipakai habis dipakai nilai balik produktif konsumtif jangan hindari
tujuan alat cara pakainya instrumen netral baik buruk risiko berisiko bermanfaat bisnis
kebutuhan pokok ya ampun cuy bro sis kak gengs guys-guys
asri adem nyaman premium sekitar sekitarnya kawasan cluster perumahan hunian rumah-rumah
lantai desain lokasi dekat deket jauh pohon pohonnya suasana suasananya area-nya
kampusnya universitasnya satu-kampus
""".split())

AMBIGUOUS = EN & ID
EN_ONLY = EN - ID
ID_ONLY = ID - EN
