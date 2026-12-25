# -*- coding: utf-8 -*-
# Cebuano: mga ngalan sa mga panahon ug mga linya sa sibilisasyon. ERAS[n] = (ngalan, mga tuig, usa ka sentence, kaluwasan, sibilisasyon, buhat sa Dios); LINES[n] = (ngalan, mga milestone, espirituhanong tema)
ERAS = {
 1: ('Sa Sinugdan', 'Genesis 1–11', 'Nagbuhat ang Dios ug gitugyan ang yuta ngadto sa tawo; nahulog ang tawo, apan nagpakita gihapon ang Dios ug grasya.', 'Ang pagbuhat, ang pagkahulog, ang lunop, ang Babel', 'Pag-uma, pagbuhi ug kahayopan, musika, bronse ug puthaw', 'Gitipigan sa grasya ang kaliwatan sa tawo'),
 2: ('Ang mga Patriarka ug ang Unang mga Sibilisasyon', 'mga 3500–1500 BC', 'Nagtukod ang mga tawo ug mga sibilisasyon daplin sa dagkong mga suba; nagtawag ang Dios ug usa ka tawo aron panalanginan ang tanang kanasoran.', 'Ang pagtawag kang Abraham; nagdumala si Jose sa Ehipto', 'Pagsulat, ang ligid, ang mga piramide, mga kodigo sa balaod', 'Ang saad sa panalangin alang sa tanang kanasoran'),
 3: ('Ang Paggawas gikan sa Ehipto ug ang Balaod', 'mga 1500–1050 BC', 'Gilukat sa Dios ang usa ka katawhan ug gipasulat ang iyang mga pulong.', 'Ang paggawas gikan sa Ehipto, ang pakigsaad sa Sinai, ang mga maghuhukom', 'Ang alpabeto, pagpanday ug puthaw, mga bukog nga orakulo', 'Mihatag ang Dios sa balaod ug gisulat ang iyang mga pulong'),
 4: ('Mga Hari ug mga Propeta', 'mga 1050–586 BC', 'Nakigsaad ang Dios kang David; ang mga propeta nagtudlo ngadto sa Hari nga moabot.', 'Si David, ang templo, ang mga propeta', 'Mikaylap ang alpabeto; ang tunel ni Hezekia; mga rituwal ug musika sa Zhou', 'Mga tagna mahitungod sa Mesiyas'),
 5: ('Pagkabihag ug Pagpangandam', '586–5 BC', 'Nagkatibulaag ang katawhan sa Dios, ug giandam ang kalibotan.', 'Pagkabihag, pagpauli, ang Septuagint', 'Pilosopiya ug siyensiya sa Griyego, si Confucius, mga dalan sa Roma, ang Dalan sa Seda', 'Usa ka pinulongan ug mga dalan nga giandam alang sa Maayong Balita'),
 6: ('Si Cristo ug ang Unang Iglesia', 'mga 5 BC–AD 313', 'Sa dihang ang hustong panahon niabot, ang Dios nagpadala sa iyang Anak; mitubo ang iglesia ilalom sa paglutos.', 'Ang pagpakatawo, ang krus, ang pagkabanhaw, ang Pentecostes', 'Inhenyeriya sa Roma, ang codex, papel', 'Ang kahingpitan sa panahon'),
 7: ('Imperyo ug Pagtuo', '313–1000', 'Mobangon ug mapukan ang mga imperyo; gitipigan sa Dios ang iyang pulong ug ang iyang iglesia.', 'Ang mga konsilyo, ang mga monasteryo, ang Iglesia sa Sidlakan didto sa China', 'Mga manuskrito nga natipigan, siyensiya sa mga Arabo, mga numero sa India ug ang sero', 'Ang kamatuoran natipigan latas sa mangitngit nga mga tuig'),
 8: ('Ang Edad Medya', '1000–1453', 'Mitungha ang mga unibersidad ug mga katedral; napugas ang mga binhi sa reporma.', 'Mga kalihokan sa pagbag-o; mga nag-una sa reporma', 'Mga unibersidad, malihok nga tipo, ang kompas, ang mekanikal nga orasan', 'Mga himan nga giandam alang sa Repormasyon'),
 9: ('Repormasyon ug ang Panahon sa Paglawig', '1453–1650', 'Mibalik ang Bibliya ngadto sa katawhan, ug nasumpay ang tibuok kalibotan.', 'Ang Repormasyon, paghubad sa Bibliya, mga misyon', 'Ang imprentahan ni Gutenberg, si Copernicus, si Galileo', 'Ang Bibliya balik sa mga kamot sa katawhan'),
 10: ('Siyensiya ug Rebaybal', '1650–1800', 'Gisusi sa mga tawo ang mga balaod sa kinaiyahan; gibag-o sa Balaang Espiritu ang mga kasingkasing.', 'Pietismo, ang rebaybal sa mga Metodista', 'Ang mekanika ni Newton, ang makina sa alisngaw, pagbakuna', 'Ang rebaybal nagbag-o sa katilingban'),
 11: ('Industriya ug Misyon', '1800–1914', 'Giusab sa mga makina ang kalibotan; miabot ang Maayong Balita sa kinatumyan sa yuta.', 'Ang dakong siglo sa mga misyon; ang pagwagtang sa pagkaulipon', 'Mga riles sa tren, ang telegrapo, suga nga de-koryente, mikrobiyolohiya', 'Ang Maayong Balita ngadto sa kinatumyan sa yuta'),
 12: ('Usa ka Pangkalibotanong Panahon ug ang Atong Paglaom', '1914 hangtod karon', 'Labaw sa kaniadto ang gahom sa tawo, ug ingon man ang iyang panginahanglan. Mobalik ang Ginoo.', 'Paghubad sa Bibliya, ang iglesia sa tibuok kalibotan, ang paglaom sa pagbalik ni Cristo', 'Paglupad, mga computer, ang internet, kawanangan, mga gene, artificial intelligence', 'Misyon ug pagtukaw'),
}
LINES = {
 1: ('Pagsulat ug Komunikasyon', 'Cuneiform, ang alpabeto, papel, pag-imprenta, ang internet', 'Ang Pulong ug ang mga pulong'),
 2: ('Astronomiya ug ang Kalendaryo', 'Mga kalendaryo, si Copernicus, ang telescope, ang telescope sa kawanangan', 'Ang kalangitan nagpadayag sa himaya sa Dios'),
 3: ('Matematika', 'Pag-ihap, geometriya, sero, calculus', 'Ang kahusay sa binuhat'),
 4: ('Pisika ug Kemika', 'Ang lever, mekanika, electromagnetism, ang atomo', 'Kaniya ang tanang butang nahiusa'),
 5: ('Kinabuhi ug Medisina', 'Mga tambal nga tanom, mga ospital, mga bakuna, mga antibiotic, mga gene', 'Kaluoy ug pag-ayo'),
 6: ('Pag-uma ug Pagkaon', 'Pagdaro, irigasyon, pagpuli-puli sa tanom, ang Green Revolution', 'Ang among tinapay sa matag-adlaw'),
 7: ('Enerhiya ug mga Makina', 'Kalayo, ang ligid sa tubig, alisngaw, koryente, gahom nukleyar', 'Gahom ug pagpugong sa kaugalingon'),
 8: ('Transportasyon ug ang Dagat', 'Ang ligid, mga dalan, ang kompas, mga riles sa tren, mga ayroplano', 'Lakaw ngadto sa tibuok kalibotan'),
 9: ('Pagtukod ug mga Siyudad', 'Ang mga piramide, ang templo, ang mga katedral, ang skyscraper', 'Ang Babel ug ang balay sa Dios'),
 10: ('Arte ug Musika', 'Ang Mga Salmo, notasyon sa musika, si Bach, si Handel', 'Pagsimba ug katahom'),
 11: ('Balaod ug Hustisya', 'Ang Napulo ka Sugo, mga kodigo sa balaod, tawhanong katungod, pagwagtang sa pagkaulipon', 'Hustisya ug kaluoy'),
 12: ('Edukasyon ug Pagkat-on', 'Ang sinagoga, ang akademya, ang unibersidad, Sunday school, mga tulunghaan alang sa mga babaye', 'Ang pagkahadlok sa GINOO mao ang sinugdanan sa kaalam'),
}
