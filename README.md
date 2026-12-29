# BiblePDF — Полная коллекция Библии в формате PDF на 110 языках мира

Единая открытая коллекция чистых книжных PDF-изданий полных канонических текстов Библии (все **66 книг** Ветхого и Нового Завета) на **110 языках** (всего **161 824 страниц**, **3 451 698 стихов**, суммарно **1033.5 МБ**), собранная из [BibleXML](https://github.com/mkoldaev/BibleXML).

Онлайн-чтение и скачивание всех 110 PDF: **[theholybible.site/pdf/](https://theholybible.site/pdf/)**

## Карта охвата мира (110 языков)

![Карта охвата мира (110 языков)](./world_coverage_110.svg)

## Возможности каждого PDF-файла

- **Встроенные рубрики слева (PDF Outlines)** с автооткрытием (`/PageMode /UseOutlines`):
  - `Содержание`
  - **Ветхий Завет** → 5 канонических разделов (Пятикнижие, Исторические, Поэтические, Большие и Малые пророки) → 39 книг → главы.
  - **Новый Завет** → Евангелия, Деяния, Соборные послания, Послания ап. Павла, Откровение → главы.
- **Книжный формат B5 (176 × 250 мм), 1 колонка**: крупный шрифт, колонтитулы с текущей книгой и диапазоном глав, 1-страничное оглавление.
- **Нативный полнотекстовый поиск (`Ctrl+F` / `Cmd+F`)**: чистый Unicode-текст без переносов слов (`hyphenate: false`).
- **Поддержка всех 26 письменностей мира**: латиница, кириллица (вкл. церковнославянский), RTL (арабский, персидский, урду, пушту, курдский, синдхи, уйгурский, иврит, сирийский), CJK, индийские и ЮВА-письменности, эфиопский, армянский, грузинский, греческий.

## Сборка из исходников

Требования: `python3`, `PyMuPDF` (`fitz`) и `typst`.

```bash
# Собрать один или несколько языков
python3 tools/build_pdf.py ru en

# Собрать все 110 языков параллельно
python3 tools/build_pdf.py --all --workers 8
```

## Все 110 языков проекта

| № | Страна | Язык | Код | Страниц | Рубрик | PDF-файл | Перевод |
|---:|---|---|---|---:|---:|---|---|
| 1 | Азербайджан | [Азербайджанский (Azərbaycan)](./az/README.md) | `az` | 1 307 | 1 266 | [`azbible.pdf`](./az/azbible.pdf) (12.56 МБ) | Müqəddəs Kitab |
| 2 | Албания, Косово | [Албанский (Shqip)](./sq/README.md) | `sq` | 1 438 | 1 266 | [`sqbible.pdf`](./sq/sqbible.pdf) (5.36 МБ) | Bibla Shqip |
| 3 | Армения | [Армянский (Հայերեն)](./hy/README.md) | `hy` | 1 643 | 1 272 | [`hybible.pdf`](./hy/hybible.pdf) (6.05 МБ) | Etchmiadzin (1994) |
| 4 | Афганистан, Пакистан | [Пушту (پښتو)](./ps/README.md) | `ps` | 1 210 | 1 266 | [`psbible.pdf`](./ps/psbible.pdf) (14.41 МБ) | Pashto Bible (2019) |
| 5 | Бангладеш, Индия | [Бенгальский (বাংলা)](./bn/README.md) | `bn` | 1 698 | 1 266 | [`bnbible.pdf`](./bn/bnbible.pdf) (24.22 МБ) | Bengali ERV |
| 6 | Беларусь | [Белорусский (Беларуская)](./be/README.md) | `be` | 1 342 | 1 267 | [`bebible.pdf`](./be/bebible.pdf) (5.11 МБ) | Пераклад Васіля Сёмухі |
| 7 | Болгария | [Болгарский (Български)](./bg/README.md) | `bg` | 1 449 | 1 266 | [`bgbible.pdf`](./bg/bgbible.pdf) (5.22 МБ) | Българска Библия (1940) |
| 8 | Босния и Герцеговина | [Боснийский (Bosanski)](./bs/README.md) | `bs` | 1 235 | 1 266 | [`bsbible.pdf`](./bs/bsbible.pdf) (4.82 МБ) | Biblija (Bosanski) |
| 9 | Бразилия, Португалия, Ангола, Мозамбик | [Португальский (Português)](./pt/README.md) | `pt` | 1 421 | 1 266 | [`ptbible.pdf`](./pt/ptbible.pdf) (5.20 МБ) | João Ferreira de Almeida |
| 10 | Ватикан | [Латинский (Latina)](./la/README.md) | `la` | 1 316 | 1 268 | [`labible.pdf`](./la/labible.pdf) (4.91 МБ) | Vulgata |
| 11 | Великобритания | [Валлийский (Cymraeg)](./cy/README.md) | `cy` | 1 509 | 1 266 | [`cybible.pdf`](./cy/cybible.pdf) (5.75 МБ) | Beibl Cymraeg (2015) |
| 12 | Великобритания | [Гэльский (Gàidhlig)](./gd/README.md) | `gd` | 1 625 | 1 266 | [`gdbible.pdf`](./gd/gdbible.pdf) (6.00 МБ) | Am Bìoball Gàidhlig |
| 13 | Венгрия | [Венгерский (Magyar)](./hu/README.md) | `hu` | 1 414 | 1 266 | [`hubible.pdf`](./hu/hubible.pdf) (5.38 МБ) | Károli Gáspár |
| 14 | Вьетнам | [Вьетнамский (Tiếng Việt)](./vi/README.md) | `vi` | 1 432 | 1 266 | [`vibible.pdf`](./vi/vibible.pdf) (16.94 МБ) | Bản Truyền Thống (1934) |
| 15 | Гаити | [Гаитянский (Kreyòl)](./ht/README.md) | `ht` | 1 373 | 1 266 | [`htbible.pdf`](./ht/htbible.pdf) (5.00 МБ) | Bib La (BSA) |
| 16 | Германия, Австрия, Швейцария | [Немецкий (Deutsch)](./de/README.md) | `de` | 1 553 | 1 266 | [`debible.pdf`](./de/debible.pdf) (5.60 МБ) | Lutherbibel |
| 17 | Греция, Кипр | [Греческий (Ελληνικά)](./gr/README.md) | `gr` | 1 472 | 1 266 | [`grbible.pdf`](./gr/grbible.pdf) (26.26 МБ) | Vamvas |
| 18 | Грузия | [Грузинский (ქართული)](./ka/README.md) | `ka` | 1 527 | 1 268 | [`kabible.pdf`](./ka/kabible.pdf) (7.69 МБ) | Georgian Patriarchate |
| 19 | Дания, Гренландия | [Датский (Dansk)](./da/README.md) | `da` | 1 326 | 1 266 | [`dabible.pdf`](./da/dabible.pdf) (5.04 МБ) | Dansk Bibel (1931/1933) |
| 20 | Египет, Саудовская Аравия, Ирак, Марокко | [Арабский (العربية)](./ara/README.md) | `ara` | 814 | 1 266 | [`arabible.pdf`](./ara/arabible.pdf) (10.47 МБ) | Smith & Van Dyke |
| 21 | Зимбабве, Мозамбик | [Шона (chiShona)](./sn/README.md) | `sn` | 1 468 | 1 266 | [`snbible.pdf`](./sn/snbible.pdf) (11.59 МБ) | Bhaibheri Dzvene (1949) |
| 22 | Израиль | [Иврит (עברית)](./heb/README.md) | `heb` | 762 | 1 266 | [`hebbible.pdf`](./heb/hebbible.pdf) (6.21 МБ) | Masoretic OT + NT |
| 23 | Индонезия | [Индонезийский (Bahasa Indonesia)](./id/README.md) | `id` | 1 901 | 1 266 | [`idbible.pdf`](./id/idbible.pdf) (6.11 МБ) | Alkitab Indonesia (TL) |
| 24 | Индонезия | [Яванский (Basa Jawa)](./jv/README.md) | `jv` | 1 873 | 1 266 | [`jvbible.pdf`](./jv/jvbible.pdf) (6.17 МБ) | Kitab Suci (LAI) |
| 25 | Индонезия | [Сунданский (Basa Sunda)](./su/README.md) | `su` | 1 558 | 1 266 | [`subible.pdf`](./su/subible.pdf) (5.48 МБ) | Kitab Suci (LAI) |
| 26 | Иран, Афганистан | [Персидский (فارسی)](./fa/README.md) | `fa` | 1 047 | 1 266 | [`fabible.pdf`](./fa/fabible.pdf) (13.60 МБ) | Tarjumeh-ye Qadim |
| 27 | Ирландия | [Ирландский (Gaeilge)](./ga/README.md) | `ga` | 1 647 | 1 266 | [`gabible.pdf`](./ga/gabible.pdf) (5.89 МБ) | An Bíobla Naofa (1817) |
| 28 | Исландия | [Исландский (Íslenska)](./is/README.md) | `is` | 1 350 | 1 266 | [`isbible.pdf`](./is/isbible.pdf) (5.21 МБ) | Íslenska Biblían (1981) |
| 29 | Испания, Андорра | [Каталанский (Català)](./ca/README.md) | `ca` | 1 371 | 1 266 | [`cabible.pdf`](./ca/cabible.pdf) (5.30 МБ) | Bíblia Catalana Interconfessional |
| 30 | Испания, Мексика, Аргентина, Колумбия | [Испанский (Español)](./es/README.md) | `es` | 1 390 | 1 266 | [`esbible.pdf`](./es/esbible.pdf) (5.20 МБ) | Reina-Valera |
| 31 | Испания, Франция | [Баскский (Euskara)](./eu/README.md) | `eu` | 1 388 | 1 266 | [`eubible.pdf`](./eu/eubible.pdf) (5.08 МБ) | Elizen Arteko Biblia (2008) |
| 32 | Испания | [Галисийский (Galego)](./gl/README.md) | `gl` | 1 341 | 1 265 | [`glbible.pdf`](./gl/glbible.pdf) (5.10 МБ) | A Biblia Galega (SEPT) |
| 33 | Италия, Швейцария | [Итальянский (Italiano)](./it/README.md) | `it` | 1 436 | 1 266 | [`itbible.pdf`](./it/itbible.pdf) (5.39 МБ) | Riveduta / Diodati |
| 34 | Казахстан | [Казахский (Қазақша)](./kk/README.md) | `kk` | 1 726 | 1 266 | [`kkbible.pdf`](./kk/kkbible.pdf) (6.10 МБ) | Киелі Кітап |
| 35 | Камбоджа | [Кхмерский (ភាសាខ្មែរ)](./km/README.md) | `km` | 1 318 | 1 266 | [`kmbible.pdf`](./km/kmbible.pdf) (24.53 МБ) | Khmer Standard Version (2005) |
| 36 | Киргизия | [Киргизский (Кыргызча)](./ky/README.md) | `ky` | 1 599 | 1 266 | [`kybible.pdf`](./ky/kybible.pdf) (5.51 МБ) | Ыйык Китеп (2004) |
| 37 | Китай, Казахстан | [Уйгурский (ئۇيغۇرچە)](./ug/README.md) | `ug` | 1 314 | 1 266 | [`ugbible.pdf`](./ug/ugbible.pdf) (10.44 МБ) | Муқәддәс Китап |
| 38 | Китай, Тайвань, Сингапур | [Китайский (中文)](./zh/README.md) | `zh` | 944 | 1 266 | [`zhbible.pdf`](./zh/zhbible.pdf) (4.25 МБ) | 和合本 (CUV) |
| 39 | Конго - Киншаса, Конго - Браззавиль | [Лингала (Lingála)](./ln/README.md) | `ln` | 1 701 | 1 265 | [`lnbible.pdf`](./ln/lnbible.pdf) (5.46 МБ) | Biblia Lingala (2020) |
| 40 | Лаос | [Лаосский (ພາສາລາວ)](./lo/README.md) | `lo` | 1 454 | 1 266 | [`lobible.pdf`](./lo/lobible.pdf) (24.53 МБ) | Lao Revised Version (2012) |
| 41 | Латвия | [Латышский (Latviešu)](./lv/README.md) | `lv` | 1 377 | 1 265 | [`lvbible.pdf`](./lv/lvbible.pdf) (5.31 МБ) | Latviešu Bībele (1965) |
| 42 | Литва | [Литовский (Lietuvių)](./lt/README.md) | `lt` | 1 188 | 1 266 | [`ltbible.pdf`](./lt/ltbible.pdf) (4.83 МБ) | Lietuviška Biblija |
| 43 | Мадагаскар | [Малагасийский (Malagasy)](./mg/README.md) | `mg` | 1 623 | 1 265 | [`mgbible.pdf`](./mg/mgbible.pdf) (5.44 МБ) | Ny Baiboly (1865) |
| 44 | Малайзия, Бруней-Даруссалам, Сингапур | [Малайский (Bahasa Melayu)](./ms/README.md) | `ms` | 1 722 | 1 266 | [`msbible.pdf`](./ms/msbible.pdf) (5.68 МБ) | Alkitab Berita Baik (1996) |
| 45 | Мальта | [Мальтийский (Malti)](./mt/README.md) | `mt` | 1 316 | 1 268 | [`mtbible.pdf`](./mt/mtbible.pdf) (6.17 МБ) | Il-Bibbja (GBM) |
| 46 | Международный | [Эсперанто (Esperanto)](./eo/README.md) | `eo` | 1 360 | 1 266 | [`eobible.pdf`](./eo/eobible.pdf) (4.93 МБ) | Londona Biblio (1926) |
| 47 | Монголия, Китай | [Монгольский (Монгол)](./mn/README.md) | `mn` | 1 494 | 1 266 | [`mnbible.pdf`](./mn/mnbible.pdf) (5.40 МБ) | Ариун Библи (2013) |
| 48 | Мьянма (Бирма) | [Бирманский (မြန်မာဘာသာ)](./my/README.md) | `my` | 1 895 | 1 266 | [`mybible.pdf`](./my/mybible.pdf) (25.64 МБ) | Judson Bible (1928) |
| 49 | Непал, Индия, Бутан | [Непальский (नेपाली)](./ne/README.md) | `ne` | 1 565 | 1 266 | [`nebible.pdf`](./ne/nebible.pdf) (24.13 МБ) | Nepali Bible (NBS) |
| 50 | Нигерия, Нигер, Гана | [Хауса (Hausa)](./ha/README.md) | `ha` | 1 431 | 1 266 | [`habible.pdf`](./ha/habible.pdf) (6.35 МБ) | Littafi Mai-tsarki (2013) |
| 51 | Нигерия | [Игбо (Igbo)](./ig/README.md) | `ig` | 1 442 | 1 266 | [`igbible.pdf`](./ig/igbible.pdf) (8.46 МБ) | Baịbụl Nsọ (2006) |
| 52 | Нигерия, Бенин, Того | [Йоруба (Yorùbá)](./yo/README.md) | `yo` | 1 302 | 1 266 | [`yobible.pdf`](./yo/yobible.pdf) (15.39 МБ) | Bíbélì Mímọ́ (2010) |
| 53 | Нидерланды, Бельгия, Суринам | [Нидерландский (Nederlands)](./du/README.md) | `du` | 1 589 | 1 266 | [`dubible.pdf`](./du/dubible.pdf) (5.53 МБ) | Statenvertaling |
| 54 | Новая Зеландия | [Маори (Te Reo Māori)](./mi/README.md) | `mi` | 1 589 | 1 266 | [`mibible.pdf`](./mi/mibible.pdf) (5.14 МБ) | Te Paipera Tapu |
| 55 | Норвегия | [Норвежский (Norsk)](./no/README.md) | `no` | 1 366 | 1 266 | [`nobible.pdf`](./no/nobible.pdf) (5.05 МБ) | Det Norsk Bibelselskap (1930) |
| 56 | Пакистан, Индия | [Урду (اردو)](./ur/README.md) | `ur` | 1 161 | 1 266 | [`urbible.pdf`](./ur/urbible.pdf) (14.82 МБ) | Urdu Revised Version (OV) |
| 57 | Пакистан, Индия | [Синдхи (سنڌي)](./sd/README.md) | `sd` | 1 217 | 1 266 | [`sdbible.pdf`](./sd/sdbible.pdf) (12.45 МБ) | Sindhi Bible |
| 58 | Пакистан, Индия | [Панджаби (ਪੰਜਾਬੀ)](./pa/README.md) | `pa` | 1 221 | 1 266 | [`pabible.pdf`](./pa/pabible.pdf) (22.46 МБ) | Punjabi IRV |
| 59 | Парагвай, Аргентина | [Гуарани (Avañe'ẽ)](./gn/README.md) | `gn` | 1 598 | 1 266 | [`gnbible.pdf`](./gn/gnbible.pdf) (7.03 МБ) | Ñandejára Ñe'ẽ |
| 60 | Перу, Боливия, Эквадор | [Кечуа (Runasimi)](./qu/README.md) | `qu` | 1 726 | 1 266 | [`qubible.pdf`](./qu/qubible.pdf) (5.75 МБ) | Diospa Simin Qellqa (2010) |
| 61 | Польша | [Польский (Polski)](./pl/README.md) | `pl` | 2 691 | 1 266 | [`plbible.pdf`](./pl/plbible.pdf) (10.13 МБ) | Biblia Gdańska (1881) |
| 62 | Республика Корея, КНДР | [Корейский (한국어)](./ko/README.md) | `ko` | 1 466 | 1 266 | [`kobible.pdf`](./ko/kobible.pdf) (5.05 МБ) | 개역한글판 (KRV 1961) |
| 63 | Россия | [Башкирский (Башҡортса)](./ba/README.md) | `ba` | 1 510 | 1 266 | [`babible.pdf`](./ba/babible.pdf) (5.55 МБ) | Изге Яҙма (2023) |
| 64 | Россия | [Чеченский (Нохчийн)](./ce/README.md) | `ce` | 1 672 | 1 266 | [`cebible.pdf`](./ce/cebible.pdf) (5.90 МБ) | Делан Йозанаш |
| 65 | Россия, Беларусь, Казахстан | [Русский](./ru/README.md) | `ru` | 1 390 | 1 268 | [`rubible.pdf`](./ru/rubible.pdf) (5.16 МБ) | Русский Синодальный перевод |
| 66 | Россия, Беларусь, Украина, Сербия | [Церковнославянский (Словѣ́ньскъ)](./cu/README.md) | `cu` | 1 198 | 1 269 | [`cubible.pdf`](./cu/cubible.pdf) (5.26 МБ) | Елизаветинская Библия (1757) |
| 67 | Россия | [Татарский (Татарча)](./tt/README.md) | `tt` | 1 643 | 1 266 | [`ttbible.pdf`](./tt/ttbible.pdf) (5.62 МБ) | Изге Язма (2015) |
| 68 | Россия | [Чувашский (Чӑвашла)](./cv/README.md) | `cv` | 1 520 | 1 266 | [`cvbible.pdf`](./cv/cvbible.pdf) (5.36 МБ) | Сӑваплӑ Ҫыру |
| 69 | Руанда, Уганда, Конго - Киншаса | [Киньяруанда (Ikinyarwanda)](./rw/README.md) | `rw` | 1 456 | 1 266 | [`rwbible.pdf`](./rw/rwbible.pdf) (5.10 МБ) | Bibiliya Yera (2001) |
| 70 | Румыния, Молдова | [Румынский (Română)](./ro/README.md) | `ro` | 1 395 | 1 266 | [`robible.pdf`](./ro/robible.pdf) (5.34 МБ) | Dumitru Cornilescu |
| 71 | Северная Македония | [Македонский (Македонски)](./mk/README.md) | `mk` | 1 465 | 1 266 | [`mkbible.pdf`](./mk/mkbible.pdf) (5.37 МБ) | Македонска Библија |
| 72 | Сербия, Черногория, Босния и Герцеговина | [Сербский (Српски)](./sr/README.md) | `sr` | 1 295 | 1 266 | [`srbible.pdf`](./sr/srbible.pdf) (4.79 МБ) | Даничић–Караџић |
| 73 | Сирия, Ирак, Ливан | [Сирийский (ܣܘܪܝܝܐ)](./syr/README.md) | `syr` | 1 180 | 1 276 | [`syrbible.pdf`](./syr/syrbible.pdf) (43.58 МБ) | Peshitta |
| 74 | Словакия | [Словацкий (Slovenčina)](./sk/README.md) | `sk` | 1 261 | 1 274 | [`skbible.pdf`](./sk/skbible.pdf) (5.08 МБ) | Katolícky preklad SSV |
| 75 | Словения | [Словенский (Slovenščina)](./sl/README.md) | `sl` | 1 326 | 1 266 | [`slbible.pdf`](./sl/slbible.pdf) (5.05 МБ) | Slovenski standardni prevod |
| 76 | Соединенные Штаты, Великобритания, Канада, Австралия | [Английский (English)](./en/README.md) | `en` | 1 498 | 1 266 | [`enbible.pdf`](./en/enbible.pdf) (5.25 МБ) | King James Version (KJV) |
| 77 | Сомали, Эфиопия, Джибути | [Сомали (Soomaali)](./so/README.md) | `so` | 1 706 | 1 266 | [`sobible.pdf`](./so/sobible.pdf) (5.78 МБ) | Kitaabka Quduuska ah (2018) |
| 78 | Таджикистан | [Таджикский (Тоҷикӣ)](./tg/README.md) | `tg` | 1 568 | 1 266 | [`tgbible.pdf`](./tg/tgbible.pdf) (5.51 МБ) | Китоби Муқаддас (1992) |
| 79 | Таиланд | [Тайский (ไทย)](./th/README.md) | `th` | 1 469 | 1 266 | [`thbible.pdf`](./th/thbible.pdf) (20.21 МБ) | Thai KJV |
| 80 | Танзания, Кения, Уганда, Конго - Киншаса | [Суахили (Kiswahili)](./sw/README.md) | `sw` | 1 472 | 1 266 | [`swbible.pdf`](./sw/swbible.pdf) (5.12 МБ) | Swahili Union Version (SUV) |
| 81 | Туркменистан | [Туркменский (Türkmençe)](./tk/README.md) | `tk` | 1 536 | 1 266 | [`tkbible.pdf`](./tk/tkbible.pdf) (5.46 МБ) | Mukaddes Kitap (2016) |
| 82 | Турция, Ирак, Иран, Сирия | [Курдский (Kurdî)](./ku/README.md) | `ku` | 1 103 | 1 266 | [`kubible.pdf`](./ku/kubible.pdf) (9.51 МБ) | Kitêba Pîroz |
| 83 | Турция, Кипр | [Турецкий (Türkçe)](./tr/README.md) | `tr` | 1 252 | 1 266 | [`trbible.pdf`](./tr/trbible.pdf) (4.83 МБ) | Kutsal Kitap (Yeni Çeviri) |
| 84 | Узбекистан, Афганистан | [Узбекский (Oʻzbekcha)](./uz/README.md) | `uz` | 1 640 | 1 266 | [`uzbible.pdf`](./uz/uzbible.pdf) (5.72 МБ) | Muqaddas Kitob (UZB) |
| 85 | Украина | [Украинский (Українська)](./uk/README.md) | `uk` | 1 361 | 1 267 | [`ukbible.pdf`](./uk/ukbible.pdf) (5.14 МБ) | Переклад Івана Огієнка |
| 86 | Филиппины | [Себуано (Cebuano)](./ceb/README.md) | `ceb` | 1 863 | 1 266 | [`cebbible.pdf`](./ceb/cebbible.pdf) (5.99 МБ) | Ang Biblia (PBS) |
| 87 | Филиппины | [Филиппинский (Tagalog)](./tl/README.md) | `tl` | 1 784 | 1 266 | [`tlbible.pdf`](./tl/tlbible.pdf) (5.76 МБ) | Ang Dating Biblia (1905) |
| 88 | Финляндия | [Финский (Suomi)](./fi/README.md) | `fi` | 1 479 | 1 266 | [`fibible.pdf`](./fi/fibible.pdf) (5.37 МБ) | Pyhä Raamattu (1933/1938) |
| 89 | Франция, Бельгия, Швейцария, Канада | [Французский (Français)](./fr/README.md) | `fr` | 1 466 | 1 266 | [`frbible.pdf`](./fr/frbible.pdf) (5.44 МБ) | Louis Segond (1910) |
| 90 | Хорватия, Босния и Герцеговина | [Хорватский (Hrvatski)](./hr/README.md) | `hr` | 1 216 | 1 268 | [`hrbible.pdf`](./hr/hrbible.pdf) (4.79 МБ) | Biblija (Hrvatski) |
| 91 | Чехия | [Чешский (Čeština)](./cs/README.md) | `cs` | 1 301 | 1 266 | [`csbible.pdf`](./cs/csbible.pdf) (5.19 МБ) | Bible kralická (BKR) |
| 92 | Швеция, Финляндия | [Шведский (Svenska)](./sv/README.md) | `sv` | 1 474 | 1 266 | [`svbible.pdf`](./sv/svbible.pdf) (5.44 МБ) | Svenska 1917 |
| 93 | Шри-Ланка | [Сингальский (සිංහල)](./si/README.md) | `si` | 1 545 | 1 266 | [`sibible.pdf`](./si/sibible.pdf) (17.32 МБ) | Sinhala NRSV |
| 94 | Эритрея, Эфиопия | [Тигринья (ትግርኛ)](./ti/README.md) | `ti` | 1 258 | 1 266 | [`tibible.pdf`](./ti/tibible.pdf) (5.00 МБ) | መጽሓፍ ቅዱስ (Tigrinya) |
| 95 | Эстония | [Эстонский (Eesti)](./et/README.md) | `et` | 1 334 | 1 266 | [`etbible.pdf`](./et/etbible.pdf) (5.04 МБ) | Eesti Piibel (1997) |
| 96 | Эфиопия, Кения | [Оромо (Afaan Oromoo)](./om/README.md) | `om` | 1 616 | 1 266 | [`ombible.pdf`](./om/ombible.pdf) (5.57 МБ) | Macaafa Qulqulluu |
| 97 | Эфиопия | [Амхарский (አማርኛ)](./am/README.md) | `am` | 1 178 | 1 266 | [`ambible.pdf`](./am/ambible.pdf) (4.72 МБ) | Haile Selassie 1962 |
| 98 | Южно-Африканская Республика, Намибия | [Африкаанс (Afrikaans)](./af/README.md) | `af` | 1 493 | 1 266 | [`afbible.pdf`](./af/afbible.pdf) (5.29 МБ) | Afrikaans 1933/1953 |
| 99 | Южно-Африканская Республика | [Коса (isiXhosa)](./xh/README.md) | `xh` | 1 527 | 1 266 | [`xhbible.pdf`](./xh/xhbible.pdf) (5.47 МБ) | IBhayibhile (1996) |
| 100 | Южно-Африканская Республика | [Зулу (isiZulu)](./zu/README.md) | `zu` | 1 495 | 1 266 | [`zubible.pdf`](./zu/zubible.pdf) (5.21 МБ) | IBhayibheli Elingcwele (2020) |
| 101 | Япония | [Японский (日本語)](./jap/README.md) | `jap` | 1 501 | 1 266 | [`japbible.pdf`](./jap/japbible.pdf) (12.53 МБ) | 口語訳聖書 (Kougo-yaku) |
| 102 | Индия | [Маратхи (मराठी)](./mr/README.md) | `mr` | 1 481 | 1 266 | [`mrbible.pdf`](./mr/mrbible.pdf) (23.92 МБ) | Marathi OV (BSI) |
| 103 | Индия | [Хинди (हिन्दी)](./hin/README.md) | `hin` | 1 316 | 1 266 | [`hinbible.pdf`](./hin/hinbible.pdf) (20.77 МБ) | Hindi OV (BSI) |
| 104 | Индия | [Ассамский (অসমীয়া)](./as/README.md) | `as` | 1 654 | 1 266 | [`asbible.pdf`](./as/asbible.pdf) (23.78 МБ) | Assamese OV (BSI) |
| 105 | Индия | [Гуджарати (ગુજરાતી)](./gu/README.md) | `gu` | 1 603 | 1 266 | [`gubible.pdf`](./gu/gubible.pdf) (24.86 МБ) | Gujarati OV (BSI) |
| 106 | Индия | [Ория (ଓଡ଼ିଆ)](./or/README.md) | `or` | 1 687 | 1 266 | [`orbible.pdf`](./or/orbible.pdf) (25.04 МБ) | Odia OV (BSI) |
| 107 | Индия, Шри-Ланка, Сингапур | [Тамильский (தமிழ்)](./tam/README.md) | `tam` | 2 120 | 1 266 | [`tambible.pdf`](./tam/tambible.pdf) (15.37 МБ) | Tamil OV (BSI) |
| 108 | Индия | [Телугу (తెలుగు)](./te/README.md) | `te` | 1 751 | 1 266 | [`tebible.pdf`](./te/tebible.pdf) (14.04 МБ) | Telugu OV (BSI) |
| 109 | Индия | [Каннада (ಕನ್ನಡ)](./kn/README.md) | `kn` | 1 820 | 1 266 | [`knbible.pdf`](./kn/knbible.pdf) (20.54 МБ) | Kannada BSI |
| 110 | Индия | [Малаялам (മലയാളം)](./ml/README.md) | `ml` | 1 915 | 1 266 | [`mlbible.pdf`](./ml/mlbible.pdf) (21.05 МБ) | Satyavedapustakam (1910) |
