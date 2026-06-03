"""
Django Management Command - Barcha savollarni DB ga import qilish

FOYDALANISH:
===========
1. Bu faylni nusxalang:
   yourapp/management/commands/import_questions.py

2. __init__.py fayllarini yarating:
   yourapp/management/__init__.py
   yourapp/management/commands/__init__.py

3. Fayldagi "yourapp" ni o'z ilovangiz nomi bilan almashtiring

4. Buyruqni ishga tushiring:
   python manage.py import_questions
"""

from django.core.management.base import BaseCommand

QUESTIONS_DATA = [
    {
        "question": "«Yengilmas Armada» halokatga uchragan sanani toping?",
        "a_answer": "1588-yilda",
        "t_answer": "A",
        "b_answer": "01572-yilda",
        "c_answer": "1566-yilda",
        "d_answer": "1609-yilda"
    },
    {
        "question": "«Germaniyaning ikki ko’zi» deb nom olgan nemis gumanistlari kimlar edi?",
        "a_answer": "Erazm Rotterdamskiy va Iogann Reyxlin",
        "t_answer": "A",
        "b_answer": "Ulrix fon Gutten va Genrix Bebel",
        "c_answer": "Krot Rubian va Konrad Seltis",
        "d_answer": "Ulrix fon Gutten va Sebastyan Brant"
    },
    {
        "question": "Yer shari bo’ylab birinchi sayohatni kim amalga oshirdi?",
        "a_answer": "Fernando Magellan",
        "t_answer": "A",
        "b_answer": "Amerigo Vespuchchi",
        "c_answer": "Xristofor Kolumb",
        "d_answer": "Bartolomeo Diash"
    },
    {
        "question": "O’rta asrlarda Yevropada kitob bosish kim tomonidan ixtiro etildi?",
        "a_answer": "Iogann Guttenberg",
        "t_answer": "A",
        "b_answer": "Jordano Bruno",
        "c_answer": "Ald Manutsiy",
        "d_answer": "Filippo Brunelleski"
    },
    {
        "question": "«Alkabala» termini qanday ma’noni bildiradi?",
        "a_answer": "Savdodan olinadigan soliq",
        "t_answer": "A",
        "b_answer": "Kontributsiya",
        "c_answer": "Ijara",
        "d_answer": "Shartnoma"
    },
    {
        "question": "Gayduklar harakati kimlarning hukmronligiga qarshi boshlagan edi?",
        "a_answer": "Bolqon xalqlarining turklar hukmronligiga qarshi",
        "t_answer": "A",
        "b_answer": "Bolqon xalqlarining mo’g’ul-tatarlar hukmronligiga qarshi",
        "c_answer": "Bolgarlarning vizantiyaliklar hukmronligiga qarshi",
        "d_answer": "Bolqon xalqlarining feodal zulmi kuchayishiga qarshi"
    },
    {
        "question": "Kosovo maydonidagi jang qachon va qaysi davlatlar o’rtasida bo’lgan?",
        "a_answer": "1389-yilda Serbiya va Turkiya o’rtasida",
        "t_answer": "A",
        "b_answer": "1393-yil Bolgariya va Turkiya o’rtasida",
        "c_answer": "1340-yil Chexiya va Turkiya o’rtasida",
        "d_answer": "1360-yil Bosniya va Turkiya o’rtasida"
    },
    {
        "question": "Reformatsiyaga qarshi kurash olib borgan orden nomini aniqlang?",
        "a_answer": "Iezuitlar ordeni",
        "t_answer": "A",
        "b_answer": "Fransiskanlar ordeni",
        "c_answer": "Qilichbardorlar ordeni",
        "d_answer": "Tevton ordeni"
    },
    {
        "question": "«Suprematiya to’g’risidagi akt» qachon e’lon qilindi?",
        "a_answer": "1534-yilda",
        "t_answer": "A",
        "b_answer": "1521-yilda",
        "c_answer": "1539-yilda",
        "d_answer": "1549-yilda"
    },
    {
        "question": "Qaysi hukmdor haqida zamondoshlari «uning yer-mulklarida hech qachon quyosh botmaydi» der edilar?",
        "a_answer": "Genrix VIII Tyudor",
        "t_answer": "A",
        "b_answer": "Karl V",
        "c_answer": "Genrix IV Burbon",
        "d_answer": "Yelizaveta I"
    },
    {
        "question": "Ingliz qirolichasi Mariya Tyudor siyosati qanday oqibatga olib keldi?",
        "a_answer": "Mamlakatda katolik reaksiyasining tantana qilishiga",
        "t_answer": "A",
        "b_answer": "absolyutizmning mustahkamlanishiga",
        "c_answer": "1489-yilgi parlament akti bilan g’ov tutuvchilar uchun uylarni, tomorqalarni yaylovlarga aylantirishning qat’iyan man etilishiga",
        "d_answer": "Ishlab chiqaruvchi kuchlarning ishlab chiqarish vositalaridan maxrum bo’lishiga"
    },
    {
        "question": "Xitoyda Min sulolasining hukmronligi davri qaysi yillarni o’z ichiga oladi?",
        "a_answer": "1368-1644-yillar",
        "t_answer": "A",
        "b_answer": "1399-1461-yillar",
        "c_answer": "1154-1399-yillar",
        "d_answer": "1057-1181-yillar"
    },
    {
        "question": "1525-yilda Germaniyada bo’lib o’tgan dehqonlar urushi vaqtida qabul qilingan «Geylbronn dasturi»ning muallifi kim edi?",
        "a_answer": "Vendel Gipler",
        "t_answer": "A",
        "b_answer": "Yakov Rorbax",
        "c_answer": "Florian Geyer",
        "d_answer": "Gets fon Berlixingen"
    },
    {
        "question": "Qaysi olimning taklifiga binoan yangi qit’aga Amerigo Vespuchchining nomi berilgan edi?",
        "a_answer": "Valdzemyuller",
        "t_answer": "A",
        "b_answer": "Paolo Toskanelli",
        "c_answer": "Yan Amos Komenskiy",
        "d_answer": "Gugo Grotsiy"
    },
    {
        "question": "«Yangi Organon» asari muallifini toping.",
        "a_answer": "Frensis Bekon",
        "t_answer": "A",
        "b_answer": "Galileo Galiley",
        "c_answer": "Jordano Bruno",
        "d_answer": "Nikolo Makiavelli"
    },
    {
        "question": "«Pauperizm» termini qanday ma’noni anglatadi?",
        "a_answer": "Ommaviy faqirlik",
        "t_answer": "A",
        "b_answer": "Shaxsiy erkinlik",
        "c_answer": "Krepostnoylik",
        "d_answer": "Qulchilik"
    },
    {
        "question": "Fransuz feodallarining salbiy hislatlarini fosh qiluvchi «Gargantyua va Pantagryuel» asarining muallifi kim?",
        "a_answer": "Fransua Rable",
        "t_answer": "A",
        "b_answer": "Jan Lefevr d’ Etapl",
        "c_answer": "Jan Kalvin",
        "d_answer": "Tomas Mor"
    },
    {
        "question": "Angliyaning «Ost-Indiya» kompaniyasi qachon tuzildi?",
        "a_answer": "1600-yil",
        "t_answer": "A",
        "b_answer": "1601-yil",
        "c_answer": "1602-yil",
        "d_answer": "1607-yil"
    },
    {
        "question": "1572-yilning 24-avgustida yuz bergan tarixiy voqeani aniqlang.",
        "a_answer": "«Varfolomey tuni»",
        "t_answer": "A",
        "b_answer": "«Gugenotlar konfederatsiyasining tuzilishi»",
        "c_answer": "Fransiyada katolik ligasining tashkil topishi",
        "d_answer": "Arras uniyasining tashkil etilishi"
    },
    {
        "question": "Fransiyaning qaysi hukmdori davrida mamlakatda ichki nizolarga barham berish maqsadida «Qirolning qirq kuni» tartibi joriy etilgan edi?",
        "a_answer": "Lyudovik IX davrida (1226-1270)",
        "t_answer": "A",
        "b_answer": "Lyudovik VII davrida (1137-1180)",
        "c_answer": "Filipp II Avgust davrida (1180-1223)",
        "d_answer": "Filipp IV Chiroyli davrida (1285-1314)"
    },
    {
        "question": "Fransiyada diniy urushlar qachon va qaysi sulh bilan tugadi?",
        "a_answer": "1598-yil «Nant»",
        "t_answer": "A",
        "b_answer": "1560-yil «Ambuaz»",
        "c_answer": "1582-yil «Parij»",
        "d_answer": "1590-yil «Lill»"
    },
    {
        "question": "Birinchi Bolgar podsholigi qachon va kim boshchiligida tashkil topdi?",
        "a_answer": "VII asrda, Asparux",
        "t_answer": "A",
        "b_answer": "X asrda, Meshko I",
        "c_answer": "IX asrda, Oleg",
        "d_answer": "X asrda, Boleslav I"
    },
    {
        "question": "Katolik cherkovida ayrim shaxslarni dindan chetlashtirish huquqi kimga tegishli?",
        "a_answer": "Papaga",
        "t_answer": "A",
        "b_answer": "Arxiyepiskopga",
        "c_answer": "Patriarxga",
        "d_answer": "Yepiskopga"
    },
    {
        "question": "Abel Tasman nomi qaysi hududlarning kashf etilishi bilan bog’liq?",
        "a_answer": "Yangi Zelandiya, Fidji va Tonga orollari",
        "t_answer": "A",
        "b_answer": "Antil orollari",
        "c_answer": "Yashil umid burni",
        "d_answer": "Nyufaundlend oroli"
    },
    {
        "question": "German xalqining «Muqaddas Rim imperiyasi»ga asos solgan hukmdor nomini aniqlang.",
        "a_answer": "Otton I",
        "t_answer": "A",
        "b_answer": "Genrix I Qushboz",
        "c_answer": "Konrad II",
        "d_answer": "Genrix III"
    },
    {
        "question": "Angliyada Styuartlar sulolasining hukmronligi qachon boshlandi?",
        "a_answer": "1603yil",
        "t_answer": "A",
        "b_answer": "1688 yil",
        "c_answer": "1649 yil",
        "d_answer": "1598 yil"
    },
    {
        "question": "“Manufaktura”  so’zining aynan tarjamasi qanday ma’noni bildiradi?",
        "a_answer": "“Qo’l sanoati”",
        "t_answer": "A",
        "b_answer": "“Ko’pchilik mehnati”.",
        "c_answer": "“Tovar ishlab chiqarish”",
        "d_answer": "“Mashina ishlab chiqarishi”"
    },
    {
        "question": "Yangi davr tsivilizatsiyasi qanday nom olgan edi?",
        "a_answer": "G’arb sivilizatsiyasi",
        "t_answer": "A",
        "b_answer": "Sharq sivilizatsiyasi",
        "c_answer": "Grek-rim sivilizatsiyasi",
        "d_answer": "Umuminsoniy sivilizatsiya"
    },
    {
        "question": "Angliyada qaysi kuchlar qirol hokimyatining tayanchi hisoblangan?",
        "a_answer": "Oqsuyak zodagonlar, feodal dvoryanlar.",
        "t_answer": "A",
        "b_answer": "Yangi dvoryanlar, jentrilar.",
        "c_answer": "Yersiz dehqonlar, manufaktura ishchilari.",
        "d_answer": "Anglikan cherkovini isloh qilish tarafdorlari bo’lgan puritanlar"
    },
    {
        "question": "Angliyada Oliy komissiya va YUlduzli palata nima uchun tashkil qilingan edi?",
        "a_answer": "Qirol hokimiyati dushmanlariga qarshi kurashish uchun.",
        "t_answer": "A",
        "b_answer": "Qirolga muxolifatda bo’lgan kuchlarga rahbarlik qilish uchun",
        "c_answer": "G’ov tutish jarayonini tugatish uchun.",
        "d_answer": "Parlament islohotini amalga oshirish uchun."
    },
    {
        "question": "Angliya parlamenti qachon  “Huquqlar to’g’risidagi petitsiyani e’lon qildi?",
        "a_answer": "1628 yilda.",
        "t_answer": "A",
        "b_answer": "1640 yilda.",
        "c_answer": "1649 yilda.",
        "d_answer": "1689 yilda."
    },
    {
        "question": "Angliyada torilar partiyasi kimning manfaatlarini ifodalar edi?",
        "a_answer": "Konservativ yer egalari va boshqa reaktsiya kuchlarining.",
        "t_answer": "A",
        "b_answer": "Burjuaziya bilan yangi dvoryanlarning.",
        "c_answer": "Shahar hunarmandlari va ishchilarning.",
        "d_answer": "Kambag’al dehqonlarning."
    },
    {
        "question": "Ishchilar tomonidan mashina-mexanizmlarni buzib tashlashga qaratilgan harakat  qanday nom olgan edi?",
        "a_answer": "Luddizm",
        "t_answer": "A",
        "b_answer": "Opportunizm.",
        "c_answer": "Vandalizm.",
        "d_answer": "Legitimizm"
    },
    {
        "question": "Frantsiyada  “rotyure”  deb kimlarga aytganlar?",
        "a_answer": "Savdo ishlari bilan shug’ullanuvchi past tabaqadagi kishilarga",
        "t_answer": "A",
        "b_answer": "Erkin  dehqonlarga",
        "c_answer": "Katolik cherkovining yuqori qatlamiga mansub ruhoniylarga",
        "d_answer": "Qaram  dehqonlarga"
    },
    {
        "question": "Frantsiyada kolbertizmning asosiy e’tibori nimaga qaratilgan edi?",
        "a_answer": "Tashqi savdoni kuchaytirishga",
        "t_answer": "A",
        "b_answer": "Frantsiyaning tashqi dushmanlarini tor-mor etishga",
        "c_answer": "Qirol hokimyati muxolifatini yo’q qilishga",
        "d_answer": "Mamlakatda kapitalistik munosabatlarni o’rnatilishiga"
    },
    {
        "question": "Frantsiyada Ta’sis majlisi qachon  “Inson va fuqaro huquqlari Deklaratsiyasi”ni e’lon qildi?",
        "a_answer": "1789 yil 26 avgustda.",
        "t_answer": "A",
        "b_answer": "1791 yil 22 sentabrda.",
        "c_answer": "1788 yil  18 martda.",
        "d_answer": "1789 yil 14 iyulda."
    },
    {
        "question": "Frantsiyadagi burjua inqilobi davrida qabul qilingan La-SHapele qonunining mazmuni nimadan iborat edi?",
        "a_answer": "Ishchilarning tashkilotlar tuzish va ish tashlashlarini taqiqlashdan.",
        "t_answer": "A",
        "b_answer": "Qirol armiyasini tarqatib yuborishdan.",
        "c_answer": "Milliy gvardiya tuzib, aholini qurollantirishdan.",
        "d_answer": "Umumiy harbiy majburiyat joriy qilishdan."
    },
    {
        "question": "Napoleon I taxtdan tushirilgach Frantsiya taxtiga kim o’tirdi?",
        "a_answer": "Qirol Lyudovik XVIII.",
        "t_answer": "A",
        "b_answer": "Qirolicha  Elizaveta Orleanskaya.",
        "c_answer": "Qirol Lyudovik XVII.",
        "d_answer": "Qirol Lyudovik XIX."
    },
    {
        "question": "Nemis davlatlarini birlashtirgan Reyn ittifoqi qachon tashkil topdi?",
        "a_answer": "1806 yilda",
        "t_answer": "A",
        "b_answer": "1809 yilda",
        "c_answer": "1812 yilda",
        "d_answer": "1828 yilda"
    },
    {
        "question": "Frantsiyaning qaysi imperatori Italiyani birlashishiga yordam berishga va’da  bergani uchun  “Karbonariy”  laqabini olgan edi?",
        "a_answer": "Napoleon III",
        "t_answer": "A",
        "b_answer": "Napoleon II",
        "c_answer": "Napoleon I",
        "d_answer": "Lyudovik XIX"
    },
    {
        "question": "Italiyada amalga oshirilgan  “Ma’rifatli absolyutizm”  islohotlaridan ko’zlangan maqsad nima edi?",
        "a_answer": "Feodal jamiyat asoslarini mustahkamlash",
        "t_answer": "A",
        "b_answer": "Respublika boshqaruvini joriy qilish.",
        "c_answer": "Yagona Italiya milliy davlatini barpo etish.",
        "d_answer": "Feodal tuzumni tugatish."
    },
    {
        "question": "Italiyada  Risorjimento harakati qachon boshlangan edi?",
        "a_answer": "XVIII asr oxiridan.",
        "t_answer": "A",
        "b_answer": "XIX asr o’rtalarida.",
        "c_answer": "XVII asr o’rtalaridagi ingliz burjua inqilobi bilan birgalikda.",
        "d_answer": "Buyuk geografik kashfiyotlar bilan birgalikda."
    },
    {
        "question": "Italiyadagi karbonariylar harakatining maqsadi nimadan iborat edi?",
        "a_answer": "Yagona Italiya milliy davlatini barpo etish.",
        "t_answer": "A",
        "b_answer": "Mamlakatdagi siyosiy tarqoqlikni  mustahkamlash.",
        "c_answer": "Chet elliklar bilan hamkorlikni kuchaytirish",
        "d_answer": "Mamlakatga kapitalistik munosabatlarning kirib kelishiga yo’l qo’ymaslik"
    },
    {
        "question": "“Yosh Italiya”  nomli yagona umumitalyan inqilobiy tashkilotining asoschisi kim?",
        "a_answer": "J.Madzini.",
        "t_answer": "A",
        "b_answer": "J.Garibaldi.",
        "c_answer": "K.B.Kavur.",
        "d_answer": "Montanelli."
    },
    {
        "question": "Yagona Italiya qirolligi tashkil topgan dastlabki davrda qaysi hududlar  uning tarkibiga kirmay qolgan edi?",
        "a_answer": "Venetsiya va Rim.",
        "t_answer": "A",
        "b_answer": "Vatikan va Rim.",
        "c_answer": "Genuya va Neapol.",
        "d_answer": "Pemont va Sitsiliya."
    },
    {
        "question": "Avstriya-Vengriya imperiyasi qachon tashkil topdi?",
        "a_answer": "1867 yilda.",
        "t_answer": "A",
        "b_answer": "1871 yilda.",
        "c_answer": "1875 yilda.",
        "d_answer": "1856 yilda."
    },
    {
        "question": "Shimoliy Amerikada mustamlakalar mustaqilligi masalasiga bag‘ishlangan birinchi Kontinental kongress qachon chaqirilgan edi?",
        "a_answer": "1774 yilda.",
        "t_answer": "A",
        "b_answer": "1770 yilda.",
        "c_answer": "1773 yilda.",
        "d_answer": "1775 yilda."
    },
    {
        "question": "Shimoliy Amerikada Mustaqillik urushi qachon boshlandi?",
        "a_answer": "1775 yilda.",
        "t_answer": "A",
        "b_answer": "1773 yilda.",
        "c_answer": "1770 yilda.",
        "d_answer": "1774 yilda."
    },
    {
        "question": "AQSHdagi Mustaqillik Deklaratsiyasi loyihasini kim yozgan edi?",
        "a_answer": "T.Jefferson",
        "t_answer": "A",
        "b_answer": "B.Franklin",
        "c_answer": "J.Vashington",
        "d_answer": "T.Peyn"
    },
    {
        "question": "AQSH Konstitutsiyasi ijodkorlari qaysi g‘oyalarga asoslanib ish ko‘rdilar?",
        "a_answer": "Hokimyatning taqsimlanishi va teng huquqliligi to‘g‘risidagi g‘oyalarga",
        "t_answer": "A",
        "b_answer": "AQSHning Amerika qit’asida gegemonligi to‘g‘risidagi g‘oyalarga.",
        "c_answer": "AQSHning qulay geostrategik mavqeiga asoslanish to‘g‘risidagi g‘oyalarga.",
        "d_answer": "Barcha javoblar to‘g‘ri."
    },
    {
        "question": "AQSH Konstitutsiyasi yangi shtatlarning AQSHga qo‘shilishini qanday tamoyil asosida belgilab qo‘ygan edi?",
        "a_answer": "SHtat aholisi 60 mingdan kam bo‘lmasligi kerak.",
        "t_answer": "A",
        "b_answer": "SHtatdagi qora tanli aholi oq tanli aholidan ko‘p bo‘lmasligi kerak.",
        "c_answer": "SHtatda inson huquqlari e’lon qilingan bo‘lishi kerak.",
        "d_answer": "SHtatdagi qullar soni ozod aholidan ko‘p bo‘lmasligi kerak."
    },
    {
        "question": "AQSH  “Monro doktrinasi”ni qachon e’lon qilgan edi?",
        "a_answer": "1823 yilda.",
        "t_answer": "A",
        "b_answer": "1787 yilda.",
        "c_answer": "1795 yilda.",
        "d_answer": "1815 yilda."
    },
    {
        "question": "AQSH Rus Amerikasini (Aleut orollari va Alyaska)  Rossiyadan  qachon sotib olgan edi?",
        "a_answer": "1867 yilda.",
        "t_answer": "A",
        "b_answer": "1856 yilda.",
        "c_answer": "1872 yilda.",
        "d_answer": "1787 yilda."
    },
    {
        "question": "AQSHda Demokratik partiya qachon tashkil topgan deb hisoblanadi?",
        "a_answer": "1828 yilda.",
        "t_answer": "A",
        "b_answer": "1854 yilda.",
        "c_answer": "1787 yilda.",
        "d_answer": "1867 yilda."
    },
    {
        "question": "AQSHdagi abolitsionistlar harakati qanday harakat edi?",
        "a_answer": "Mamlakatda qulchilikni bekor qilinishini talab qilib chiqqan harakat.",
        "t_answer": "A",
        "b_answer": "Mamlakatda erkin yerlarni o‘zboshimchalik bilan egallab olishga qaratilgan harakat.",
        "c_answer": "Mamlakatda konstitutsion monarxiya o‘rnatish tarafdorlarining harakati.",
        "d_answer": "Mamlakatda qulchilikni saqlab qolishga qaratilgan harakat"
    },
    {
        "question": "Ispan mustamlakachilarining Amerikadagi mustamlakalarda hindular jamoasini asoratga  solishning dastlabki shaklining nomi",
        "a_answer": "Enkomenda",
        "t_answer": "A",
        "b_answer": "Alkabala",
        "c_answer": "Qosiq",
        "d_answer": "Kommuneros"
    },
    {
        "question": "XVIII asrning 70-yillarida ispan mustamlakachilarning cheklashlariga qarshi qaratilgan        «komuneros»  ( «umumiy ish himoyachilari») harakati qayerda paydo bo’ldi?",
        "a_answer": "Yangi Granadada",
        "t_answer": "A",
        "b_answer": "Kubada",
        "c_answer": "Gaitida",
        "d_answer": "Venesuelada"
    },
    {
        "question": "1786 yilda Rossiyaga kelib, rus hukumatidan yordam olgan Lotin Amerikalik vatanparvarni ko’rsating:",
        "a_answer": "Fransisko de Miranda",
        "t_answer": "A",
        "b_answer": "Tussen-Luvertyur",
        "c_answer": "Simon Bolivar",
        "d_answer": "Fransisko de Paula Santander"
    },
    {
        "question": "Gaiti orolidagi negr-qullar va ozod negrlarning qo’zg’oloni qachon boshlandi?",
        "a_answer": "1792 yilda",
        "t_answer": "A",
        "b_answer": "1794 yilda",
        "c_answer": "1789 yilda",
        "d_answer": "1790 yilda"
    },
    {
        "question": "1803 yilda Fransiya turmasida halok bo‘lgan Lotin Amerikalik kurashchini aniqlang",
        "a_answer": "Tussen-Luvertyur",
        "t_answer": "A",
        "b_answer": "Fransisko de Paula Santander",
        "c_answer": "Fransisko de Miranda",
        "d_answer": "Simon Bolivar"
    },
    {
        "question": "Ispaniyaga  1816 yilda turmada halok bo’lgan Lotin Amerikalik kurashchini aniqlang",
        "a_answer": "Fransisko de Miranda",
        "t_answer": "A",
        "b_answer": "Simon Bolivar",
        "c_answer": "Tussen-Luvertyur",
        "d_answer": "Fransisko de Paula Santander"
    },
    {
        "question": "1819 yilda tashkil topgan Buyuk Kolumbiya davlati keyinchalik (1830 y) qaysi davlatlarga ajraldi.",
        "a_answer": "Venesuela, Kolumbiya va Ekvadorga",
        "t_answer": "A",
        "b_answer": "Kosta-Rika, Nikaragua va Gondurasga",
        "c_answer": "Gvatemala, Salvador va Paragvayga",
        "d_answer": "Boliviya, Salvador va Kolumbiyaga"
    },
    {
        "question": "Qaysi davlatning nomi S.Bolivar sharafiga Boliviya deb o‘zgartirildi?",
        "a_answer": "Tog‘li Peru",
        "t_answer": "A",
        "b_answer": "Yangi Granada",
        "c_answer": "Agnostura",
        "d_answer": "Gvatemala"
    },
    {
        "question": "Yandi davrda Yaponiya bilan AQSH o’rtasidagi dastlabki noteng bitim qachon tuzidi7",
        "a_answer": "1854 yilda",
        "t_answer": "A",
        "b_answer": "1852 yilda",
        "c_answer": "1864 yilda",
        "d_answer": "1848 yilda"
    },
    {
        "question": "1867 yilda Yaponiya taxtiga o’tirgan imperatorni aniqlang",
        "a_answer": "Mutsixito",
        "t_answer": "A",
        "b_answer": "Arisugava",
        "c_answer": "Tanaka",
        "d_answer": "Xamaguti"
    },
    {
        "question": "Yaponiyada qachon knyazliklarni batamom tugatish va Yaponiyani prefekturalarga ajratish to’g’risida farmon chiqarildi?",
        "a_answer": "1871 yilda",
        "t_answer": "A",
        "b_answer": "1869 yilda",
        "c_answer": "1874 yilda",
        "d_answer": "1876 yilda"
    },
    {
        "question": "Yaponiyada 1881 yilda qaysi partiya tashkil topdi?",
        "a_answer": "«Konstitutsion – liberal partiya» (Dziyuto)",
        "t_answer": "A",
        "b_answer": "«Imperator konstitutsion partiyasi»ni (Teyseyto)",
        "c_answer": "«Islohotlar va taraqqiyot konstitutsion partiyasi» (Kaysinto)",
        "d_answer": "«Vatanparvarlar jamiyati»"
    },
    {
        "question": "Yaponiya qachon teng huquqli bo’lmagan bitimlardan xalos bo’la oldi?",
        "a_answer": "1911 yilda",
        "t_answer": "A",
        "b_answer": "1874 yilda",
        "c_answer": "1889 yilda",
        "d_answer": "1908 yilda"
    },
    {
        "question": "1889-yilda Yaponiyada qanday siyosiy voqea sodir bo’ldi?",
        "a_answer": "Yaponiya konstitutsiyasi ishlab chiqilib,  qabul qilindi.",
        "t_answer": "A",
        "b_answer": "Yaponiyanda prefekturalar tashkil qilindi.",
        "c_answer": "Yaponiyada dastlabki burjua-pomeshchik partiyalari tashkil topdi.",
        "d_answer": "Yaponiya teng huquqli bo’lmagan bitimlardan xalos bo’ldi"
    },
    {
        "question": "Yaponiya qachon Koreyaga teng huquqli bo’lmagan bitimni qabul qildirdi?",
        "a_answer": "1876 yilda",
        "t_answer": "A",
        "b_answer": "1882 yilda",
        "c_answer": "1908 yilda",
        "d_answer": "1895 yilda"
    },
    {
        "question": "Simonoseki  sulh shartnomasi qachon tuzildi?",
        "a_answer": "1895 yil 17 aprelda",
        "t_answer": "A",
        "b_answer": "1905 yil 17 sentyabrda",
        "c_answer": "1899  yil 21 maptda",
        "d_answer": "1906 yil 12 iyulda"
    },
    {
        "question": "Angliyaning  Xitoy hukumatiga taziyq o’tkazish maqsadida 1793 yilda Xitoyga yuborilgan maxsus missiyasining rahbarini aniqlang",
        "a_answer": "lord Makartney",
        "t_answer": "A",
        "b_answer": "Lord Amxerst",
        "c_answer": "General Kitchener",
        "d_answer": "Lord  Dizraeli"
    },
    {
        "question": "Xitoyning Yangi tarixida teng huquqli bo’lmagan birinchi shartnoma qachon tuzilgan edi?",
        "a_answer": "1842 yil 29 avgustda",
        "t_answer": "A",
        "b_answer": "1841 yil 16 sentyabrda",
        "c_answer": "1844 yil 31 avgustda",
        "d_answer": "1845 yil 12 martda"
    },
    {
        "question": "Xitoyning Yangi tarixida teng huquqli bo’lmagan birinchi shartnoma qaysi davlatlar bilan tuzilgan edi?",
        "a_answer": "Xitoy bilan Angliya o’rtasida",
        "t_answer": "A",
        "b_answer": "Xitoy bilan Angliya va Frantsiya o’rtasida",
        "c_answer": "Xitoy bilan Angliya va AQSH o’rtasida",
        "d_answer": "Xitoy bilan Angliya, Frantsiya va AQSH o’rtasida"
    },
    {
        "question": "Xitoydagi Taypinlar qo’zg’oloni qachon bo’lib o’tdi?",
        "a_answer": "1850-1864 yillarda",
        "t_answer": "A",
        "b_answer": "1644-1684 yillarda",
        "c_answer": "1856-1860 yillarda",
        "d_answer": "1855-1868 yillarda"
    },
    {
        "question": "I-jahon urushi yakunlariga bag’ishlangan  Parij tinchlik konferentsiyasi qachon boshlandi?",
        "a_answer": "1919 yil  yanvarda",
        "t_answer": "A",
        "b_answer": "1920 yil yanvarda",
        "c_answer": "1918 yil  oktyabrda",
        "d_answer": "1919 yil noyabrda"
    },
    {
        "question": "I jahon urushi yakunlariga bag’ishlangan  Parij tinchlik konferentsiyasida qaysi tashkilîtga asîs sîlindi?",
        "a_answer": "Millatlar Ligasiga",
        "t_answer": "A",
        "b_answer": "Butunjahîn valyuta fîndiga",
        "c_answer": "“Umumiy bîzîr”ga (“Yevrîpa iqtisodiy hamjamiyatiga”ga)",
        "d_answer": "Mandat tizimi tashkilîtiga"
    },
    {
        "question": "I jahon urushi yakunlariga bag’ishlangan  Parij tinchlik konferentsiyasida Antantaning  Avstriya bilan tuzgan sulh bitimi qanday nîmlangan edi?",
        "a_answer": "Sĺn-Jĺrmĺn sulh bitimi",
        "t_answer": "A",
        "b_answer": "Trianîn sulh bitimi",
        "c_answer": "Nĺyi sulh bitimi",
        "d_answer": "Vĺrsal sulh bitimi"
    },
    {
        "question": "I jahon urushi yakunlariga bag’ishlangan  Parij tinchlik konferentsiyasida Antantaning  Bîlgariya bilan tuzgan sulh bitimi qanday nîmlangan edi?",
        "a_answer": "Nĺyi sulh bitimi",
        "t_answer": "A",
        "b_answer": "Trianîn sulh bitimi",
        "c_answer": "Sevr sulh bitimi",
        "d_answer": "Sĺn-Jĺrmĺn sulh bitimi"
    },
    {
        "question": "I jahon urushi yakunlariga bag’ishlangan  Parij tinchlik konferentsiyasida Antantaning  Turkiya bilan tuzgan sulh bitimi qanday nîmlangan edi?",
        "a_answer": "Sĺvr sulh bitimi",
        "t_answer": "A",
        "b_answer": "Trianîn sulh bitimi",
        "c_answer": "Sĺn-Jĺrmĺn sulh bitimi",
        "d_answer": "Vĺrsal sulh bitimi"
    },
    {
        "question": "I jahon urushidan kĺyingi Vashingtîn őalqarî konferentsiyasi qachîn bo’lib o’tdi?",
        "a_answer": "1921-1922 yilda",
        "t_answer": "A",
        "b_answer": "1919-1920 yilda",
        "c_answer": "1920-1921 yilda",
        "d_answer": "1922-1923 yilda"
    },
    {
        "question": "I jahon urushidan kĺyingi Vashingtîn őalqarî konferentsiyasida qabul qilingan  “To’rt davlat shartnîmasi”da qanday masala ko’rilgan edi?",
        "a_answer": "Tinch îkĺanidagi mulklar daőlsizligini kafîlatlash",
        "t_answer": "A",
        "b_answer": "Maőfiy diplîmatiyaga yo’l qo’ymaslik",
        "c_answer": "Dĺngizda qurîllanishni chĺklash",
        "d_answer": "Őitîyning yaőlitligi va suvĺrĺnitĺtini e’tirîf etish"
    },
    {
        "question": "I jahon urushidan kĺyingi Vashingtîn őalqarî konferentsiyasida qabul qilingan  “Bĺsh davlat shartnîmasi”da qanday masala ko’rilgan edi?",
        "a_answer": "Dĺngizda qurîllanishni chĺklash",
        "t_answer": "A",
        "b_answer": "Maőfiy diplîmatiyaga yo’l qo’ymaslik",
        "c_answer": "Tinch îkĺanidagi mulklar daőlsizligini kafîlatlash",
        "d_answer": "Őitîyning yaőlitligi va suvĺrĺnitĺtini e’tirîf etish"
    },
    {
        "question": "I jahon urushidan kĺyingi Vashingtîn őalqarî konferentsiyasida qabul qilingan  “To’qqiz davlat shartnîmasi”da qanday masala ko’rilgan edi?",
        "a_answer": "Őitîyning yaőlitligi va suvĺrĺnitĺtini e’tirîf etish",
        "t_answer": "A",
        "b_answer": "Tinch îkĺanidagi mulklar daőlsizligini kafîlatlash",
        "c_answer": "Maőfiy diplîmatiyaga yo’l qo’ymaslik",
        "d_answer": "Dĺngizda qurîllanishni chĺklash"
    },
    {
        "question": "Angliyaning I jahîn urushidagi yo’qîtishlari qanchaga tĺng edi?",
        "a_answer": "750 mingdin îrtiq kishi halîk bo’ldi, 5 mln.ga yaqini mayib-majruh bo’ldi",
        "t_answer": "A",
        "b_answer": "2 mln 750 mingdin îrtiq kishi halîk bo’ldi, 4 mln.ga yaqini mayib-majruh bo’ldi",
        "c_answer": "3 mln 250 mingdin îrtiq kishi halîk bo’ldi, 2 mln.ga yaqini mayib-majruh bo’ldi",
        "d_answer": "150 mingdin îrtiq kishi halîk bo’ldi, 1 mln.ga yaqini mayib-majruh bo’ldi"
    },
    {
        "question": "I jahon urushidan kĺyin Angliya qachîndan bîshlab kapitalizmning qisman mustahkamlanish davriga kirdi",
        "a_answer": "1924 yildan",
        "t_answer": "A",
        "b_answer": "1922 yildan",
        "c_answer": "1926 yildan",
        "d_answer": "1934 yildan"
    },
    {
        "question": "Angliya davlati qachîn SSSRni tan îlib, u bilan diplîmatik alîqa o’rnatdi?",
        "a_answer": "1924 yilda",
        "t_answer": "A",
        "b_answer": "1922 yilda",
        "c_answer": "1926 yilda",
        "d_answer": "1934 yilda"
    },
    {
        "question": "Britaniyada 30-yillarda fashistlari ittifîqini kim tuzgan edi.",
        "a_answer": "Îsvald Mîsli",
        "t_answer": "A",
        "b_answer": "A.Brian",
        "c_answer": "R.Puankarĺ",
        "d_answer": "Pîlkîvnik Dĺ Lya Rîk"
    },
    {
        "question": "Angliyada qabul qilingan Vĺstminstĺr statutlarida nimalar bĺlgilab qo’yilgan edi?",
        "a_answer": "Angliya dîminiînlariga ichki va tashqi siyosat sîhasida suvĺrĺnitĺt huquqi bĺrildi",
        "t_answer": "A",
        "b_answer": "SSSR davlati bilan har qanday alîqa taqiqlandi",
        "c_answer": "Angliya dîminiînlarining ichki va tashqi siyosat sîhasidagi huquqlari  chĺklab  qo’yildi",
        "d_answer": "AQSH bilan harbiy-siyosiy ittifîq tuzish yo’li bĺlgilandi"
    },
    {
        "question": "Angliyada uning dîminiînlari bilan bo’ladigan munîsabatlarni tartibga sîluvchi Vĺstminstĺr statutlari qachîn qabul qilindi?",
        "a_answer": "1931 yilda",
        "t_answer": "A",
        "b_answer": "1924 yilda",
        "c_answer": "1926 yilda",
        "d_answer": "1935 yilda"
    },
    {
        "question": "Frantsiyada fashistlar isyoni qachîn bo’lib o’tdi?",
        "a_answer": "1934 yilda",
        "t_answer": "A",
        "b_answer": "1927 yilda",
        "c_answer": "1931 yilda",
        "d_answer": "1937 yilda"
    },
    {
        "question": "Frantsiyada 20-yillarda fashistlar harakatining rahbari kim edi?",
        "a_answer": "Pîlkîvnik Dĺ Lya Rîk",
        "t_answer": "A",
        "b_answer": "R.Puankarĺ",
        "c_answer": "General Îsvald Mîsli",
        "d_answer": "E.Erriî"
    },
    {
        "question": "Frantsiya I jahîn urushidan kĺyin Gĺrmaniyadan undiriladigan tîvîn pulining qancha qismini îlishi bĺlgilab qo’yildi?",
        "a_answer": "52 % ini",
        "t_answer": "A",
        "b_answer": "62 % ini",
        "c_answer": "38 % ini",
        "d_answer": "70 % ini"
    },
    {
        "question": "Frantsiya davlatining 30-yillarda Ispaniya rĺspublikasiga nisbatan îlib bîrgan siyosati qanday nîmlangan edi?",
        "a_answer": "“Aralashmaslik siyosati”.",
        "t_answer": "A",
        "b_answer": "“Hamkîrlik  siyosati”.",
        "c_answer": "“Yon bĺrish siyosati",
        "d_answer": "“Yaőshi qo’shnichilik siyosati”."
    },
    {
        "question": "Gĺrmaniyada Vĺymar rĺspublikasi qachîn tashkil tîpdi?",
        "a_answer": "1919 yilda",
        "t_answer": "A",
        "b_answer": "1922 yilda",
        "c_answer": "1938 yilda",
        "d_answer": "1914 yilda"
    },
    {
        "question": "Vĺymar rĺspublikasining birinchi prĺzidĺntligiga kim saylangan edi?",
        "a_answer": "F.Ebĺrt",
        "t_answer": "A",
        "b_answer": "Shĺydĺman",
        "c_answer": "K.Libknĺőt",
        "d_answer": "Gindĺnburg"
    },
    {
        "question": "Gĺrmaniyada A.Gitlĺr bîshchiligida fashistlar qachîn őîkimiyat tĺpasiga kĺldilar?",
        "a_answer": "1933 yilda",
        "t_answer": "A",
        "b_answer": "1929 yilda",
        "c_answer": "1935 yilda",
        "d_answer": "1919 yilda"
    },
    {
        "question": "Fashistlar Gĺrmanisi qachîn Avstriyani o’ziga qo’shib îldi (anshlyus).",
        "a_answer": "1938 yilda",
        "t_answer": "A",
        "b_answer": "1935 yilda",
        "c_answer": "1939 yilda",
        "d_answer": "1941 yilda"
    },
    {
        "question": "Gĺrmaniya bilan Yapîniya o’rtasida «Antikîmintĺrn pakti» qachîn imzîlandi?",
        "a_answer": "1936 ily nîyabrda",
        "t_answer": "A",
        "b_answer": "1935 yil sentabrda",
        "c_answer": "1938 yil sentabrda",
        "d_answer": "1939 yil martda"
    },
    {
        "question": "Chĺőîslîvakiyaga qarshi qaratilgan Myunőĺn bitimi qachîn tuzilgan edi?",
        "a_answer": "1938 yilda",
        "t_answer": "A",
        "b_answer": "1939 yilda",
        "c_answer": "1936 yilda",
        "d_answer": "1940 yilda"
    },
    {
        "question": "Rîssiya qachîn Gĺrmaniya bilan sulő bitimini imzîlab, I jahîn urushidan chiqdi?",
        "a_answer": "1918 y martda",
        "t_answer": "A",
        "b_answer": "1917 y oktabrda",
        "c_answer": "1918 y sentabrda",
        "d_answer": "1917 y dĺkabrda"
    },
    {
        "question": "Gĺrmaniya uchun mo’ljallangan «Daues rĺjasi» qachîn qabul qilindi?",
        "a_answer": "1924 yilda",
        "t_answer": "A",
        "b_answer": "1922 yilda",
        "c_answer": "1928 yilda",
        "d_answer": "1933 yilda"
    },
    {
        "question": "Gĺrmaniyada Gitlĺr o’z siyosiy raqiblariga qarshi qachîn «uzun őanjarlar kĺchasi»ni o’tkazdi?",
        "a_answer": "1934 y iyunda",
        "t_answer": "A",
        "b_answer": "1933 y yanvarda",
        "c_answer": "1935 y avgustda",
        "d_answer": "1938 y sentabrda"
    },
    {
        "question": "1923 yilda ro’y bĺrgan Rur inqirîziga javîban Gĺrmaniya davlati .............",
        "a_answer": "“Passiv qarshilik”  ko’rsatish siyosatiga  (tinch yo’l bilan qarshilik ko’rsatish)  o’tdi.",
        "t_answer": "A",
        "b_answer": "“Faîl qarshilik” ko’rsatish  siyosatiga (qurîlli qarshilik ko’rsatish)  o’tdi.",
        "c_answer": "AQSH bilan harbiy-siyosiy ittifîq tuzdi.",
        "d_answer": "Sîvĺt Rîssiyasi bilan o’rnatilgan barcha  alîqalarni uzdi."
    },
    {
        "question": "Gĺrmaniyada A.Gitlĺr qachîn  rĺyőskantslĺr,  prĺzidĺnt va bîsh qo’mîndîn vakîlatlarini o’z qo’lida to’plab, chĺklanmagan hukmdîrga aylandi?",
        "a_answer": "1934  yilda.",
        "t_answer": "A",
        "b_answer": "1933  yilda.",
        "c_answer": "1932  yilda.",
        "d_answer": "1936  yilda."
    },
    {
        "question": "II jahîn urushi davrida  «Atlantika őartiyasi»ga asîs sîlgan davlatlar rahbarlarini aniqlang",
        "a_answer": "U. CHĺrchill va F. Ruzvĺlt",
        "t_answer": "A",
        "b_answer": "I. Stalin va   U. CHĺrchill",
        "c_answer": "A.Gitlĺr va B. Mussîlini",
        "d_answer": "U. Chĺrchill, I. Stalin va   va F. Ruzvĺlt"
    },
    {
        "question": "AQSH qachîn SSSR davlatini tan îlib, u bilan diplîmatik alîqa o’rnatdi?",
        "a_answer": "1933 yilda",
        "t_answer": "A",
        "b_answer": "1924 yilda",
        "c_answer": "1928 yilda",
        "d_answer": "1936 yilda"
    },
    {
        "question": "II jahîn urushida Gĺrmaniya qachîn AQSHga urush e’lîn qildi?",
        "a_answer": "1941 y dĺkabrda",
        "t_answer": "A",
        "b_answer": "1939 y sentabrda",
        "c_answer": "1940 y iyunda",
        "d_answer": "1942 y dĺkabrda"
    },
    {
        "question": "II jahîn urushi davrida AQSH (F.Ruzvĺlt), Angliya (U.CHĺrchill) va SSSR (I.Stalin) davlatlari rahbarlarining birinchi yuzma-yuz uchrashuvlari qachîn bo’lib o’tdi?",
        "a_answer": "1943 y Tĺhrîn kînfĺrĺntsiyasida",
        "t_answer": "A",
        "b_answer": "1941 y Parij kînfĺrĺntsiyasida",
        "c_answer": "1939 y Mîskva kînfĺrĺntsiyasida",
        "d_answer": "1945 y Qrim kînfĺrĺntsiyasida"
    },
    {
        "question": "Myunőĺn bitimini (1938 y.) Angliya tomonidan imzîlagan shaxs …..",
        "a_answer": "N.CHĺmbĺrlĺn.",
        "t_answer": "A",
        "b_answer": "U. Chĺrchill.",
        "c_answer": "Lloyd-Jorj.",
        "d_answer": "S.Bolduin."
    },
    {
        "question": "Vĺymar kînstitutsiyasi (Gĺrmaniya) qachon qabul qilindi?",
        "a_answer": "1919  yilda.",
        "t_answer": "A",
        "b_answer": "1924  yilda.",
        "c_answer": "1933  yilda.",
        "d_answer": "1936  yilda."
    },
    {
        "question": "II jahon urushidan oldin Yevrîpa davlatlarining ittifîqini tuzish ko’zda tutilgan  “pan-Yevrîpa kînfĺdĺratsiyasi”  lîyihasini taklif qilgan Frantsiyalik davlat arbobi",
        "a_answer": "A.Brian",
        "t_answer": "A",
        "b_answer": "J.Klĺmansî",
        "c_answer": "P. Pĺnlĺvĺ",
        "d_answer": "E. Erriî"
    },
    {
        "question": "AQSHdagi  “Da’vatkîrlik to’g’risidagi hujjat”  qaysi prĺzidĺnt davrida e’lîn qilindi?",
        "a_answer": "V.Vilsîn",
        "t_answer": "A",
        "b_answer": "F.D.Ruzvĺlt",
        "c_answer": "U.Garding.",
        "d_answer": "K.Kulij"
    },
    {
        "question": "“Amĺrika őalqining asîsiy ishi - ishbilarmînlikdir” dĺb e’lîn qilgan AQSH prĺzidĺntini aniqlang.",
        "a_answer": "K.Kulij",
        "t_answer": "A",
        "b_answer": "U.Garding.",
        "c_answer": "F.D.Ruzvĺlt",
        "d_answer": "V.Vilsîn"
    },
    {
        "question": "1923 yilda kasallanib vafît etgan AQSH prĺzidĺntini aniqlang",
        "a_answer": "U.Garding.",
        "t_answer": "A",
        "b_answer": "V.Vilsîn",
        "c_answer": "F.D.Ruzvĺlt",
        "d_answer": "K.Kulij"
    },
    {
        "question": "AQSHda 1923 yilda vafît etgan prĺzidĺnt o’rniga prĺzidĺnt bo’lgan vitsĺ-prĺzidĺntni ko’rsating",
        "a_answer": "K.Kulij",
        "t_answer": "A",
        "b_answer": "U.Garding.",
        "c_answer": "F.D.Ruzvĺlt",
        "d_answer": "V.Vilsîn"
    },
    {
        "question": "Yapîniyaning Angliya bilan 1902 yilda tuzgan bitimini qaysi xalqaro konferentsiyada bĺkîr qildi",
        "a_answer": "Vashingtîn kînfĺrĺntsiyasida",
        "t_answer": "A",
        "b_answer": "Parij kînfĺrĺntsiyasida",
        "c_answer": "London kînfĺrĺntsiyasida",
        "d_answer": "Moskva kînfĺrĺntsiyasida"
    },
    {
        "question": "1933 yilda AQSH hukumatining  Lîtin Amĺrikasi mamlakatlariga nisbatan e’lîn qilgan siyosati qanday nomlangan?",
        "a_answer": "“yaőshi qo’shnichilik”",
        "t_answer": "A",
        "b_answer": "“qamchi va shirinlik”",
        "c_answer": "“katta kaltak”",
        "d_answer": "“dollar diplomatiyasi”"
    },
    {
        "question": "AQSHda 1928 yildagi saylîvlarda g’alaba qîzînib, prĺzidĺnt bo’lgan shaősni aniqlang",
        "a_answer": "G.Guvĺr",
        "t_answer": "A",
        "b_answer": "K.Kulij",
        "c_answer": "U.Garding.",
        "d_answer": "F.D.Ruzvĺlt"
    },
    {
        "question": "AQSHda II jahîn urushi arafasida tash-qi siyosatda qaysi siyosat ustunlik qila bîshladi?",
        "a_answer": "“Baynalmilalchilik”",
        "t_answer": "A",
        "b_answer": "“YAőshi qo’shnichilik”",
        "c_answer": "“Qamchi va shirinlik”",
        "d_answer": "Izîlyatsiînizm”"
    },
    {
        "question": "AQSHda lĺnd-liz to’g’risidagi qînun qachîn qabul qilindi?",
        "a_answer": "1941 yil 11 martda",
        "t_answer": "A",
        "b_answer": "1939 yil 26 iyulda",
        "c_answer": "1938 yil 4 nîyabrda",
        "d_answer": "1942 yil 1 yanvarda"
    },
    {
        "question": "Italiyada qirîl qachon  B.Mussîlinini Bîsh vazir qilib tayinladi?",
        "a_answer": "1922 yil 28 oktabrda",
        "t_answer": "A",
        "b_answer": "1921 yil 11 martda",
        "c_answer": "1933 yil 26 iyulda",
        "d_answer": "1932 yil 1 yanvarda"
    },
    {
        "question": "SSSRda mamlakatni industrlashtirish siyosati qachon bîshlandi?",
        "a_answer": "1926 yildan",
        "t_answer": "A",
        "b_answer": "1922 yildan",
        "c_answer": "1928 yildan",
        "d_answer": "1920 yildan"
    },
    {
        "question": "I.V.Stalinning  “Buyuk burilish yili”  nîmli maqîlasi qachon e’lîn qilindi?",
        "a_answer": "1929 yil 7 nîyabrda",
        "t_answer": "A",
        "b_answer": "1933 yil 26 iyulda",
        "c_answer": "1922 yil 28 oktabrda",
        "d_answer": "1932 yil 1 yanvarda"
    },
    {
        "question": "Őitîyda barcha vatanparvar kuchlarni birlashtiđgan yagîna aksilyapîn frînti qachon tashkil tîpdi?",
        "a_answer": "1937 yil iyulida",
        "t_answer": "A",
        "b_answer": "1933 yil  iyunda",
        "c_answer": "1938 yil  mayda",
        "d_answer": "1941 yil  sentyabrda"
    },
    {
        "question": "Tarix o’qitish metodikasi  fani nimani o’rgatadi?",
        "a_answer": "Ta'lim- tarbiyaning mazmuni va metodlarini",
        "t_answer": "A",
        "b_answer": "o’tmish mutafakkirlari-ning ta'lim tarbiyaga oid ilg`or fikrlarini",
        "c_answer": "Tarbiya, maktab, maorif va pedagogika soxasidagi ilg’or fikrlami",
        "d_answer": "Turli tarixiy davrlardagi tarbiya, maktab va pedagogik nazariyalarni o’rgatadi"
    },
    {
        "question": "«Metodika» so’zining ma'nosi?",
        "a_answer": "yunoncha «tadqiqot yo'li», «bilish usuli»",
        "t_answer": "A",
        "b_answer": "Arabcha «bilim yo'li»",
        "c_answer": "Lotincha «taraqqiy qilish»",
        "d_answer": "ruscha “o’qish,o’rgatish”"
    },
    {
        "question": "Tarix o’qitish usullarini o’rganishdan maqsad nima?",
        "a_answer": "Kelgusida o’qituvchi bo’lib etishadigan talabalarni umumta’lim maktablarida o’rta maxsus kasb hunar kollejlarida va akademik litseylarida tarix o’qitishning ilmiy asoslari bilan qurollantirish",
        "t_answer": "A",
        "b_answer": "yosh avlodni vatanparvarlik ruxida tarbiyalash",
        "c_answer": "Davlat ta'lim standandartlari asosida yoshlarga tarixdan puxta bilim berish",
        "d_answer": "Sog’lom avlodni tarbiyalash"
    },
    {
        "question": "Tarix o’qitish jarayonining tarkibiy qismlari?",
        "a_answer": "o’rganishning maqsadi, mazmuni, o’qitishni tashkil etish, o’qitishning natijalari",
        "t_answer": "A",
        "b_answer": "Tarix o’qitishni tashkil qilish, tarix kursining mazmuni",
        "c_answer": "o’qitishning natijasi, o’qitishni tashkil qilish, nazorat qilish",
        "d_answer": "haqiqiy tarixiy bilimlar, o’quvchilarni rivojlanish darajasi"
    },
    {
        "question": "\"Insonga yer yuzini obod etish va uniboshqarib turish uchun aql-zakoval ato etilgan. Shuning uchun har bir inson yuksak axloqli bo’lishi lozim\" - degan fikrni ilgari surgan olim?",
        "a_answer": "A. Farobiy",
        "t_answer": "A",
        "b_answer": "Abu Ali Ibn Sino",
        "c_answer": "Abu Rayhon Beruniy",
        "d_answer": "Al-Marg’iloniy"
    },
    {
        "question": "O’zbekiston Respublikasiningta'lim tizimi quyidagilardanqaysi birini o’z ichiga oladi?`",
        "a_answer": "DTS ga muvofiq ta’lim dasturlarini amalga oshiruvchi davlat va nodavlat ta'lim muassasalarini, ta’lim sohasidagi davlat boshqaruv organlari, shuningdek ularga qarashli korxonalar, muassasalar va tashkilotlarini",
        "t_answer": "A",
        "b_answer": "DTS ga muvofiq ta’lim dasturlarini amalga oshiruvchi davlat va nodavlat ta'lim muassasalarini",
        "c_answer": "Ta’lim sohasidagi davlat boshqaruv organlari, shuningdek ularga qarashli korxonalar, muassasalar va tashkilotlarini",
        "d_answer": "Ta’lim sohasidagi davlat boshqaruv organlariga qarashli korxonalar, muassasalar va tashkilotlarini"
    },
    {
        "question": "Ta'lim sohasida O’zbekiston quyidagixalqaro va nodavlattashkilotlarning qaysilaribilan hamkorlik qiladi?",
        "a_answer": "AKSELS, AYREKS, Amerika Kollejlari Konsorsiumi",
        "t_answer": "A",
        "b_answer": "Tinchlik Korpusi, Britaniya Kengashi",
        "c_answer": "Konrad Adenauerjamg’armasi",
        "d_answer": "Amerika Kollejlari Konsorsiumi"
    },
    {
        "question": "Kadrlar tayyorlash Milliy dasturi qachon qabul qilingan?",
        "a_answer": "1997",
        "t_answer": "A",
        "b_answer": "1995",
        "c_answer": "1996",
        "d_answer": "1998"
    },
    {
        "question": "\"Ta'lim to'g’risida\"gi yangi qonun qachon qabul qilingan?",
        "a_answer": "2020",
        "t_answer": "A",
        "b_answer": "1998",
        "c_answer": "1999",
        "d_answer": "1994"
    },
    {
        "question": "Dars deb nimaga aytiladi",
        "a_answer": "Maktabda o’quvchilarga ta'lim-tarbiya berish va ularni rivojlantirish jarayonini tashkil etishning asosiy shakli",
        "t_answer": "A",
        "b_answer": "o’qitishning tashkiliy shakli",
        "c_answer": "o’quvchilarga tarbiya berish",
        "d_answer": "o’quvchi larga ta’lim berish"
    },
    {
        "question": "Davlat Ta'lim standartlari \"Ta'lim to'g’risida\"gi qonunning nechanchi moddasida bayon qilingan?",
        "a_answer": "7-modda",
        "t_answer": "A",
        "b_answer": "2-modda",
        "c_answer": "5-modda",
        "d_answer": "34-modda"
    },
    {
        "question": "Zamonaviy ta’limni tashkil etishga qo’yiladigan muhim talablar nimalardan iborat?",
        "a_answer": "Ortiqcha ruhiy va jismoniy kuch sarf etmay, qisqa vaqt ichida yuksak natijaga erishish",
        "t_answer": "A",
        "b_answer": "Ta'limning yangi ped. texnologiya uslublaridan foydalanish",
        "c_answer": "Noananaviy uslubdagi darslarni tashkil etish",
        "d_answer": "an’anaviy uslublardan foydalanib dars o’tish"
    },
    {
        "question": "\"Fikrlarning shiddatli hujumi\" metodi kim tomonidan ishlab chiqilgan?",
        "a_answer": "A.Aleksandrov tomonidan",
        "t_answer": "A",
        "b_answer": "P. Osboron tomonidan",
        "c_answer": "Y. Kamenskiy tomonidan",
        "d_answer": "E.Busli tomonidan"
    },
    {
        "question": "Tarix o’qitish jarayoni necha xil yo'l bilan o’rganiladi?",
        "a_answer": "3 ta: so’rov, amaliy va uzatish",
        "t_answer": "A",
        "b_answer": "1 ta: aralash",
        "c_answer": "2 ta: amaliy va kuzatish",
        "d_answer": "4 ta: test, so’rov, amaliyva aralash"
    },
    {
        "question": "Umumiy o’rta ta'lim davlat ta’lim standart-larini ishlab chiqish uchun qanday hujjat-lar asos qilib olingan?",
        "a_answer": "Prezident farmonlari va O’zbekiston Respublikasi Ko’nstitutsiyasi \"Ta’lim tog`risida\"gi Qonun va Kadrlar tayyorlash Milliy dasturi",
        "t_answer": "A",
        "b_answer": "Prezident farmonlari va O’zbekiston Respublikasi Ko’nstitutsiyasi",
        "c_answer": "Prezident farmonlari va Kadrlar tayyorlash Milliy dasturi",
        "d_answer": "\"Ta’lim to'g’risida\"gi Qonun"
    },
    {
        "question": "Tarix fani kursini ta’riflash usuli necha turga bo’linadi?",
        "a_answer": "2 turga: og’zaki  va yozma",
        "t_answer": "A",
        "b_answer": "2 turga: tariflash va analitik",
        "c_answer": "3 turga: amaliy, og’zaki va so’rov",
        "d_answer": "4 turga: ta’riflash, analitik, amaliy, og’zaki"
    },
    {
        "question": "Ko’rsatmali qurollarning necha turimavjud?",
        "a_answer": "2 xil: buyum va tasviriy",
        "t_answer": "A",
        "b_answer": "3 xil: buyum, tasviriy, shartli",
        "c_answer": "4 xil: buyum, voqelik, shartli, tasviriy",
        "d_answer": "5 xil: buyum, voqelik, shartli, tasviriy, analitik"
    },
    {
        "question": "Buyum ko’rsatmali qurollarga nimalar kiradi?",
        "a_answer": "Tarixiy yodgorliklar, estalik joylari, me’morchilik yodgorliklari, arxeologik topilmalar",
        "t_answer": "A",
        "b_answer": "Tarixiy va tekshuruv xaritalari, tarixiy atamalar, chizmalar, pedagogik rasmlar",
        "c_answer": "o’qitishda ishlatiladigan tarixiy tasvirlar, san’at asarlari, suratlar",
        "d_answer": "Albomlar, esdalik joylari, tarixiy atlaslar"
    },
    {
        "question": "Shartli ko’rsatmali qurollarga nimalar kiradi?",
        "a_answer": "kinofilmlar, diafilmlar, maketlar",
        "t_answer": "A",
        "b_answer": "Grafika, tasviriy san’at asarlari, suratlar, rasmlar, foto hujjatlar",
        "c_answer": "Tarixiy yodgorlik!ar, mehnat qurollari, darslikdagi rangli hujjatlar",
        "d_answer": "suratlar, rasmlar, foto hujjatlar"
    },
    {
        "question": "Tasviriy ko’rsatmali qurollar qandaymateriallarni o’z ichiga oladi?",
        "a_answer": "o’qitishda foydalanish uchun ishlangan tarixiy tasvir va albomlar",
        "t_answer": "A",
        "b_answer": "San’at asarlari, suratlar, rasmlar, foto hujjatlar, diskdagi rangli suratlar",
        "c_answer": "o’quv diopozitivlari, diofilmlar va kinofilmlar, har xil maket va modellar",
        "d_answer": "foto hujjatlar, diskdagi rangli suratlar"
    },
    {
        "question": "Maktablarda kasb hunar kollej va akademik litseylar tajribasida hujjatlar bilan ishlashning mavjud usullarini ko’rsating?",
        "a_answer": "Tarixiy hujjatlardan o’qituvchining bayonida foydalanish, o’quvchilarni hujjatli materiallar ustida ishlashga o’rgatish",
        "t_answer": "A",
        "b_answer": "o’quvchilarni hujjatli materiallar ustida ishlashga o’rgatish",
        "c_answer": "Matnni o’qib berish",
        "d_answer": "Tarixiy hujjatlardan o’qituvchining bayonida foydalanish"
    },
    {
        "question": "O’zbekiston xalqlari tarixini o’qitish jarayonidabadiiy adabiyotlardan foydalanishda nimalarga e’tibor beriladi ?",
        "a_answer": "dastur va o’quv qo’llanmasi bo’yicha ko’zda tutilgan tarixiy voqealarni jonli tarzda bayon etish, tarixiy arboblar, xalq ommasi vakillarining tipik obrazlarini ko’rsatish, tarixiy voqealar rivojlanishidagi manzarani gavdalantirish",
        "t_answer": "A",
        "b_answer": "Tarixiy arboblar, xalq ommasi vakillarini tipik obrazlarini ko’rsatish",
        "c_answer": "Tarixiy voqealar rivojlanishidagi manzarani gavdalantirish",
        "d_answer": "dastur va o’quv qo’llanmasi bo’yicha ko’zda tutilgan tarixiy voqealarni jonli tarzda bayon etish"
    },
    {
        "question": "DTS da tarix fanining o’rganish ob’ektisifatida ... tilga olinadi?",
        "a_answer": "xalqlarning o’tmishi",
        "t_answer": "A",
        "b_answer": "bashariyatning tabiiy hayoti",
        "c_answer": "bashariyatning ijtimoiy hayoti",
        "d_answer": "bashariyatning siyosiyhayoti"
    },
    {
        "question": "Tarix o’qitish jarayonining tarkibiyqismlari qaysilar?",
        "a_answer": "O’rganishning maqsadi, mazmuni, o’qitishni tashkil qilish. O’qitishning natijalari",
        "t_answer": "A",
        "b_answer": "Tarix o’qitishni tashkil qilish, tarix kursining mazmuni",
        "c_answer": "Haqiqiy tarixiy bilimlar, o’quvchilarning rivojlanish darajasi",
        "d_answer": "O’qitish tizimini yaxshilash"
    },
    {
        "question": "\"Insonga yer yuzini obod etish va uni boshqarib turish uchun aql-zakovat ato etilgan. Shuning uchun har bir inson yuksak axloqli bo’lishi lozim\" –degan fikrni ilgari surgan olim ?",
        "a_answer": "Abu Nasr Farobiy",
        "t_answer": "A",
        "b_answer": "Abu Ali Ibn Sino",
        "c_answer": "Abu Rayhon Beruniy",
        "d_answer": "Burhoniddin Marg’iloniy"
    },
    {
        "question": "Ta'lim to’g’risidagi Qonun nechta moddadan iborat?",
        "a_answer": "75 modda",
        "t_answer": "A",
        "b_answer": "62 modda",
        "c_answer": "45 modda",
        "d_answer": "48 modda"
    },
    {
        "question": "A.I.Strajev o’qitish metodlarining nechta guruhini tavsiya etgan?",
        "a_answer": "6",
        "t_answer": "A",
        "b_answer": "5",
        "c_answer": "4",
        "d_answer": "7"
    },
    {
        "question": "Ta'lim tog`risidagi qonun tarkibini aniqlang?",
        "a_answer": "11 bob 75modda",
        "t_answer": "A",
        "b_answer": "6 bob 43 madda",
        "c_answer": "5 bo’lim 37 modda",
        "d_answer": "3 bob 32 modda"
    },
    {
        "question": "Davlat ta’lim standartlarining nechta tamoyili bor ?",
        "a_answer": "8",
        "t_answer": "A",
        "b_answer": "9",
        "c_answer": "10",
        "d_answer": "11"
    },
    {
        "question": "O’zbekistonda Mustaqillik deklaratsiyasi qachon qabul qilingan?",
        "a_answer": "1990",
        "t_answer": "A",
        "b_answer": "1993",
        "c_answer": "1995",
        "d_answer": "1992"
    },
    {
        "question": "DTS bo’yicha o’quvchilarga qanday talablar qo’yilgan?",
        "a_answer": "o’quvchilarni ma’lum fan bo’yicha o’zlashtirishi lozim bo’lgan bilim, ko’nikma va malakalarni egallashlari",
        "t_answer": "A",
        "b_answer": "O’tmishning obrazlari va kartinalari",
        "c_answer": "Tarixiy voqea va hodisalarning umumiy Hususiyatini o’zlashtirish",
        "d_answer": "Tarix bo’yicha barcha bilimni egallash"
    },
    {
        "question": "O’zbekistonda mustaqillik e’lon qilingandan so'ng yangi tahrirdagi Ta'lim tog`risida\"gi Qonun qachon qabul qilingan ?",
        "a_answer": "1992",
        "t_answer": "A",
        "b_answer": "1996",
        "c_answer": "1995",
        "d_answer": "2002"
    },
    {
        "question": "Turkistonda rus - tuzem maktabini ochish loyihasini kim ishlab chiqqan?",
        "a_answer": "N.O.Rozenbax",
        "t_answer": "A",
        "b_answer": "N.K.Krupskaya",
        "c_answer": "M.N.Pokrovskiy",
        "d_answer": "N.Chernishevskiy"
    },
    {
        "question": "Yangi tahrirdagi Ta’lim to`g`risidagi qonunga asosan ta’limning necha xil turi ko’rsatilgan ?",
        "a_answer": "7",
        "t_answer": "A",
        "b_answer": "6",
        "c_answer": "5",
        "d_answer": "4"
    },
    {
        "question": "DTS umumiy o’rta ta’lim maktablari uchun qachon joriy qilindi?",
        "a_answer": "2001",
        "t_answer": "A",
        "b_answer": "2002",
        "c_answer": "2003",
        "d_answer": "2004"
    },
    {
        "question": "Toshkenda birinchi rus-tuzem maktabi qachon ochilgan?",
        "a_answer": "1884",
        "t_answer": "A",
        "b_answer": "1885",
        "c_answer": "1886",
        "d_answer": "1887"
    },
    {
        "question": "Islom huquqshunosligiga bag’ishlangan asar?",
        "a_answer": "Al-Hidoya",
        "t_answer": "A",
        "b_answer": "Qobusnoma",
        "c_answer": "Boburnoma",
        "d_answer": "Temur tuzuklari"
    },
    {
        "question": "Kadrlar tayyorlash Milliy dasturi necha bosqichda amalga oshirilmoqda?",
        "a_answer": "3",
        "t_answer": "A",
        "b_answer": "4",
        "c_answer": "5",
        "d_answer": "6"
    },
    {
        "question": "V.N. Bernadskiy darsning necha turini ko’rsatib o’tadi?",
        "a_answer": "7",
        "t_answer": "A",
        "b_answer": "6",
        "c_answer": "5",
        "d_answer": "4"
    },
    {
        "question": "Toshkent shahri Islom dunyosining ilmiy –ma’naviy markazi deb qachon e’lon qilindi?",
        "a_answer": "2007",
        "t_answer": "A",
        "b_answer": "2008",
        "c_answer": "2009",
        "d_answer": "2010"
    },
    {
        "question": "Innovatsiya darsi?",
        "a_answer": "Standartbo’lmaganan’anaviylikdanholio’quvfaoliyatiniyangishaklinitashkilqilishyo’libilano’quvchilarnita’limgaqiziqishlarinioshirishgaqaratilganmashg’ulot",
        "t_answer": "A",
        "b_answer": "Ta’lim metodi",
        "c_answer": "o’qitish jarayoni",
        "d_answer": "Ta’lim shakli"
    },
    {
        "question": "E’tiqod nima?",
        "a_answer": "O’z fikr va qarashlariga maxkam, sobitqadamlik bilan ishonish va o’zgalarni ham o’zidek xisoblab ularni lafziga ishonish",
        "t_answer": "A",
        "b_answer": "Insonni o’z-o’zini boshqarish",
        "c_answer": "ishonch",
        "d_answer": "qobiliyat"
    },
    {
        "question": "“Hayot-tarix murabbiysidir” so’zi kimga tegishli?",
        "a_answer": "Sitsiron",
        "t_answer": "A",
        "b_answer": "Karamzin",
        "c_answer": "Da Vinchi",
        "d_answer": "Belinskiy"
    },
    {
        "question": "“Tarix” ilmiy atama sifatida qancha o’zaro aloqadorlikdagi tushunchani ifodalaydi ?",
        "a_answer": "2",
        "t_answer": "A",
        "b_answer": "4",
        "c_answer": "6",
        "d_answer": "1"
    },
    {
        "question": "Metodologiya nima?",
        "a_answer": "Tadqiqot etish yo’li, nazariyasi, ta’limoti",
        "t_answer": "A",
        "b_answer": "Kashfiyotlar natijasi",
        "c_answer": "Metodlar majmuasi",
        "d_answer": "O’rganish manbai"
    },
    {
        "question": "I.N. Kazansev necha dars tipini ko’rsatadi?",
        "a_answer": "4",
        "t_answer": "A",
        "b_answer": "5",
        "c_answer": "2",
        "d_answer": "3"
    },
    {
        "question": "S.V. Ivanov necha dars tipini ko’rsatadi?",
        "a_answer": "3",
        "t_answer": "A",
        "b_answer": "2",
        "c_answer": "6",
        "d_answer": "4"
    },
    {
        "question": "Dars nima?",
        "a_answer": "Maktabda o’quvchilarga ta'lim-tarbiya berish va ularni rivojlantirish jarayonini tashkil etishning asosiy shakli",
        "t_answer": "A",
        "b_answer": "o’qitishning tashkiliy shakli",
        "c_answer": "o’quvchilarga tarbiya berish",
        "d_answer": "o’quvchi larga ta’lim berish"
    },
    {
        "question": "A.A. Vagin VI-VII sinflarda necha dars turini ko’rsatadi?",
        "a_answer": "7",
        "t_answer": "A",
        "b_answer": "6",
        "c_answer": "8",
        "d_answer": "9"
    },
    {
        "question": "A.A. Vagin 7-10 sinflarda necha dars turini ko’rsatadi?",
        "a_answer": "10",
        "t_answer": "A",
        "b_answer": "11",
        "c_answer": "12",
        "d_answer": "13"
    },
    {
        "question": "Mamlakatimizda xalq ta’limini rivojlantirishga qaratilgan qaysi hujjatlar qabul qilingan?",
        "a_answer": "Kadrlar tayyorlash milliy dasturi, ta’lim to’g’risidagi qonun, 2004-2008 yillarda maktab ta’limini rivojlantirish dasturi, 2004-2009 yillarida maktab ta’limini rivojlantirishning umummilliy davlat dasturi",
        "t_answer": "A",
        "b_answer": "Kadrlar tayyorlash milliy dasturi",
        "c_answer": "2004-2008 yillarda maktab ta’limini rivojlantirish dasturi",
        "d_answer": "Ta’lim to’g’risidagi qonun"
    },
    {
        "question": "“Parlament-jamiyat hayotining ko’zgusi” nutqi kimga tegishli?",
        "a_answer": "I.Karimov",
        "t_answer": "A",
        "b_answer": "Ivanov",
        "c_answer": "Kozansev",
        "d_answer": "Kamenskiy"
    },
    {
        "question": "Ta’lim to’g’risidagi qonunning 18- moddasi nimaga bag’ishlangan?",
        "a_answer": "Oiladagi ta’lim va mustaqil ta’lim olishga",
        "t_answer": "A",
        "b_answer": "Maktabdan tashqari ta’limga",
        "c_answer": "Boshlang`ich ta’limga",
        "d_answer": "Muammoli o’qitish"
    },
    {
        "question": "“Bizning asosiy boyligimiz, rivojlangan davlat tuzishga olib boradigan yo’ldagi asosiy tayanchimiz – insondir, yuksak malakali va yuksak ma’naviyatli insondir” degan fikr kimga tegishli?",
        "a_answer": "I. Karimov",
        "t_answer": "A",
        "b_answer": "P. Ivanov",
        "c_answer": "D.Kozansev",
        "d_answer": "Y.A. Kamenskiy"
    },
    {
        "question": "“Buyuk Vatanning buyuk farzandi: bilib qo’yki, seni Vatan kutadi” so’zlari kimga tegishli?",
        "a_answer": "G’. G’ulom",
        "t_answer": "A",
        "b_answer": "P.Ivanov",
        "c_answer": "D.Kazansev",
        "d_answer": "Y.A.Kamenskiy"
    },
    {
        "question": "Deterministik jarayon nima?",
        "a_answer": "Ta’limning narsa va hodisalarni sababiy bog`lanishlarni amalga oshirib boradigan jarayon",
        "t_answer": "A",
        "b_answer": "Salbiy ta’sirlarni aks ettirish jarayoni",
        "c_answer": "Muammoli o’qitish",
        "d_answer": "Munozarali o`qitish"
    },
    {
        "question": "Ilk marta Mustaqil O’zbekiston Respublikasining “Tabiatni muhofaza qilish tog`risida”gi maxsus qarori qachon chiqarilgan?",
        "a_answer": "1992",
        "t_answer": "A",
        "b_answer": "1995",
        "c_answer": "1991",
        "d_answer": "1993"
    },
    {
        "question": "Mamlakatimizda 2001 yil qanday nomlangan?",
        "a_answer": "Onalar va bolalar yili",
        "t_answer": "A",
        "b_answer": "Yoshlar yili",
        "c_answer": "Ayollar yili",
        "d_answer": "Qishloq taraqqiyoti yili"
    },
    {
        "question": "O’zbekistonda necha shahar tarixiy yodgorliklar ro’yxatiga kiritilgan?",
        "a_answer": "10",
        "t_answer": "A",
        "b_answer": "5",
        "c_answer": "7",
        "d_answer": "8"
    },
    {
        "question": "Mamlakatimizda necha shahar “Arxitektura qo’riqxonasi” nomini olgan?",
        "a_answer": "Samarqand, Buxoro va Xiva",
        "t_answer": "A",
        "b_answer": "Buxoro va Xiva",
        "c_answer": "Buxoro",
        "d_answer": "Buxoro va Samarqand,"
    },
    {
        "question": "O’zbekiston YuNESKO tashkilotiga qachon a’zo bo’ldi?",
        "a_answer": "1993",
        "t_answer": "A",
        "b_answer": "1992",
        "c_answer": "1999",
        "d_answer": "1991"
    },
    {
        "question": "Samarqand shahri qachon xalqaro jahon madaniy merosi ro’yxatiga kirdi?",
        "a_answer": "2002",
        "t_answer": "A",
        "b_answer": "1999",
        "c_answer": "1992",
        "d_answer": "1997"
    },
    {
        "question": "Shahrisabz shahri qachon xalqaro jahon madaniy merosi ro’yxatiga kirdi?",
        "a_answer": "2001",
        "t_answer": "A",
        "b_answer": "1999",
        "c_answer": "1992",
        "d_answer": "1997"
    },
    {
        "question": "I.Karimovning tarixchi olimlar va jurnalistlar bilan uchrashuvda so`zlagan nutqi qanday atalgan?",
        "a_answer": "Tarixiy xotirasiz kelajak yo’q",
        "t_answer": "A",
        "b_answer": "Barkamol avlod kelajak poydevori",
        "c_answer": "Ma’naviy yuksalish sari",
        "d_answer": "Muammoli o’qitish"
    },
    {
        "question": "Ta’lim isloxatini birinchi bosqichi qaysi yillarga rejalashtirilgan?",
        "a_answer": "1997-2001",
        "t_answer": "A",
        "b_answer": "1997-2000",
        "c_answer": "1997-2003",
        "d_answer": "1997-2004"
    },
    {
        "question": "Ta’lim isloxatini ikkinchi bosqichi qaysi yillarga rejalashtirilgan?",
        "a_answer": "2001-2005",
        "t_answer": "A",
        "b_answer": "1997-2000",
        "c_answer": "1997-2003",
        "d_answer": "1997-2004"
    },
    {
        "question": "“Ilm olmoqqa intilish har bir muslim va muslima uchun qarzu farzdir” so’zi qayerdagi yodgorlik darvozasiga yozilgan?",
        "a_answer": "Buxorodagi Ulug’bek madrasasi",
        "t_answer": "A",
        "b_answer": "Kesh",
        "c_answer": "Samarqand",
        "d_answer": "Toshkent"
    },
    {
        "question": "2010 yilda qaysi mualliflar tamonidan “Tarix o’qitish metodikasi” darsligi chop etildi?",
        "a_answer": "T. Toshpo’latov va Ya. G’offarov",
        "t_answer": "A",
        "b_answer": "P.Ivanov",
        "c_answer": "D.Kazansev",
        "d_answer": "Y.A.Kamenskiy"
    },
    {
        "question": "Bugungi kunda o’qitish jarayonida qanday pedogogik texnologiyalardan foydalanilmoqda?",
        "a_answer": "Klaster, blits o’yin, intervyu, iyerrarxiya, bumerang, aqliy hujum, FSMU va boshqalar",
        "t_answer": "A",
        "b_answer": "aqliy hujum, FSMU",
        "c_answer": "Klaster, blits o’yin",
        "d_answer": "intervyu, iyerrarxiya"
    },
    {
        "question": "Tarixiy xodisalar o’rtasidagi bog’lanishturlarini ko’rsating?",
        "a_answer": "ijtimoiy, siyosiy, iqtisodiy va madaniy",
        "t_answer": "A",
        "b_answer": "Sabab va oqibatli lokal bog’lanish, muvaqqat bog’lanish",
        "c_answer": "Vaqtli, lokal va ijtimoiy",
        "d_answer": "Ijtimoiy, siyosiy, madaniy"
    },
    {
        "question": "Umumiy o’rta ta'lim davlat ta’lim standartlarini ishlab chiqish uchun qanday hujjatlar asos qilib olingan?",
        "a_answer": "Prezident farmonlari va O’zbekiston Respublikasi Ko’nstitutsiyasi \"Ta’lim tog`risida\"gi Qonun va Kadrlar tayyorlash Milliy dasturi",
        "t_answer": "A",
        "b_answer": "Prezident farmonlari va O’zbekiston Respublikasi Konstitutsiyasi",
        "c_answer": "Prezident farmonlari va Kadrlar tayyorlash Milliy dasturi",
        "d_answer": "\"Ta’lim to'g’risida\"gi Qonun"
    },
    {
        "question": "Davlat ta'lim standartlarida tarix fanining nechta yo’nalishi ko’rsatib o’tilgan?",
        "a_answer": "2 ta: Jahon tarixi va O’zbekiston tarixi",
        "t_answer": "A",
        "b_answer": "1 ta: Umumiy tarix",
        "c_answer": "4 ta: Huquq, Umumiy tarix, O’zbekiston tarixi, MIO’",
        "d_answer": "3ta: Vatan tarixi, Umumiy tarix, O’zbekiston tarixi"
    },
    {
        "question": "Maktabda tarix ta’limining qanday asosiy yo’nalishlari mavjud?",
        "a_answer": "Tarixiy qonuniyatlar va tarixiy bilimlar",
        "t_answer": "A",
        "b_answer": "Tarixiy tushuncha, tarixiy ijtimoiy harakat",
        "c_answer": "Tarixiy davr, tarixiy yillar hisobi, tadrijiy voqealar-ning sodir bo’lishi, tarixiy makon, tarixiy harakat",
        "d_answer": "Tarixiy makon, tarixiy harakat"
    },
    {
        "question": "Oliy maktab ma’ruzasi va maktab ma’ruzasi qaysi jihatlari bilan farqlanadi?",
        "a_answer": "mazmun va qamrov jihatdan, o’qitish metod va usullari jihatidan, o’rganish-ning metod va usullari jihatidan",
        "t_answer": "A",
        "b_answer": "o’qitish metod va usullari jihatidan",
        "c_answer": "o’rganishning metod va usullari jihatidan",
        "d_answer": "mazmun va qamrov jihatdan"
    },
    {
        "question": "Tarixiy taraqqyotning qonuniyatlari nima?",
        "a_answer": "Tarixiy xodisalar orasidagi ob'ektiv, ichki, muhim, takrorlanib turuvchi bog’lanish",
        "t_answer": "A",
        "b_answer": "ma'lum bir davr yoki davlat uchun xos xususiyat",
        "c_answer": "Tarixiy davrlarning barchasiga tegishli va o’ziga xos tushuncha",
        "d_answer": "Jamiyat hayotidagi rivojlanish qonuniyati"
    },
    {
        "question": "A.I. Strajov tarix fani o’qituvchisining necha sifatini ko’rsatib beradi?",
        "a_answer": "4",
        "t_answer": "A",
        "b_answer": "3",
        "c_answer": "7",
        "d_answer": "5"
    },
    {
        "question": "Ma’rifat nima?",
        "a_answer": "Bilish, tanish va bilim",
        "t_answer": "A",
        "b_answer": "Odob-ahloq",
        "c_answer": "Xulq-atvor",
        "d_answer": "Kiyinish madaniyati"
    },
    {
        "question": "Iroda nima?",
        "a_answer": "Insonni o’zini-o’zi boshqarish qobiliyati o’z xulq-atvori va hatti-harakatini ongli ravishda boshqaish",
        "t_answer": "A",
        "b_answer": "ishonch",
        "c_answer": "iymon",
        "d_answer": "e’tiqod"
    },
    {
        "question": "“O’tgan davr va jahon mamlakatlar o’tmishini bilmoq – inson ko’rki va uning aqliy maxsulidir” so’zi kimga tegishli?",
        "a_answer": "Leonardo Da Vinchi",
        "t_answer": "A",
        "b_answer": "Karamzin",
        "c_answer": "Sitseron",
        "d_answer": "Belinskiy"
    },
    {
        "question": "Tarix o’qitish metodologiyasi nima?",
        "a_answer": "Tarix Fanlari doirasidagi ilmiy bilimlarni tuzulishi prinsiplariga shakli va ilmiy jihatdan tarixfani doirasida qo’llaniladigan ta’limot",
        "t_answer": "A",
        "b_answer": "Fanlar doirasidagi ilmiy bilimlar yig’indisi",
        "c_answer": "Fanlar doirasidagi ijodiy bilimlar yig’indisi",
        "d_answer": "Muammoli o’qitish"
    },
    {
        "question": "Metodika nima?",
        "a_answer": "Pedagogik fan bo’lib, ma’lum o’quv predmetini o’qitish qonuniyatlarini tadqiq etadigan maxsus fan",
        "t_answer": "A",
        "b_answer": "Ijtimoiy fan bo’lib,  ma’lumotlarni tadqiq etish",
        "c_answer": "Aniq fan bo’lib,  ijtimoiy hayotini tadqiq etish",
        "d_answer": "Muammoli o’qitish"
    },
    {
        "question": "M.A. Zinovyev darsning necha turini ko’rsatadi?",
        "a_answer": "3",
        "t_answer": "A",
        "b_answer": "5",
        "c_answer": "4",
        "d_answer": "1"
    },
    {
        "question": "A.A. Vagin V sinflarda necha dars turini ko’rsatadi?",
        "a_answer": "3",
        "t_answer": "A",
        "b_answer": "4",
        "c_answer": "5",
        "d_answer": "6"
    },
    {
        "question": "Muammoli ta’lim nima?",
        "a_answer": "O’quvchilarn imustaqil taxliliy tafakkur qobiliyatlari va tadqiqot faoliyatlarin irivojlantirib borishga yo’llovchi dars turi",
        "t_answer": "A",
        "b_answer": "Nazariyani qo’llash darsi",
        "c_answer": "Amaliyotni qo’llash darsi",
        "d_answer": "Muammoli o’qitish"
    },
    {
        "question": "Hozirgi kunda Vatanimiz tarixini qanday nomlash maqsadga muofiq deb topilmoqda?",
        "a_answer": "O’zbekiston xalqlari tarixi",
        "t_answer": "A",
        "b_answer": "Turkiston tarixi",
        "c_answer": "Turon tarixi",
        "d_answer": "Jamiyat tarixi"
    },
    {
        "question": "Mamlakatimizda 2012 yil qanday nomlandi?",
        "a_answer": "Mustahkam oila yili",
        "t_answer": "A",
        "b_answer": "Yoshlar yili",
        "c_answer": "Ayollar yili",
        "d_answer": "Qishloq taraqqiyoti yili"
    },
    {
        "question": "Tarix kursida xronologik sanalarning necha turi mavjud?",
        "a_answer": "Asosiy, tayanch va ikkinchi darajali sanalar",
        "t_answer": "A",
        "b_answer": "Asosiy",
        "c_answer": "tayanch",
        "d_answer": "ikkinchi darajali"
    },
    {
        "question": "“Tarixiy xotirasiz kelajak yo’q” asarini muallifi kim?",
        "a_answer": "I. Karimov",
        "t_answer": "A",
        "b_answer": "P.Ivanov",
        "c_answer": "D.Kazansev",
        "d_answer": "Y.A.Kamenskiy"
    },
    {
        "question": "Bugungi kunda respublikamizda necha tarixiy yo’dgorliklar bor?",
        "a_answer": "7000",
        "t_answer": "A",
        "b_answer": "700",
        "c_answer": "6000",
        "d_answer": "5000"
    },
    {
        "question": "Xiva shahri qachon xalqaro jahon madaniy merosi ro’yxatiga kirdi?",
        "a_answer": "1990",
        "t_answer": "A",
        "b_answer": "1999",
        "c_answer": "1992",
        "d_answer": "1997"
    },
    {
        "question": "Buxoro shahri qachon xalqaro jahon madaniy merosi ro’yxatiga kirdi?",
        "a_answer": "1993",
        "t_answer": "A",
        "b_answer": "1999",
        "c_answer": "1992",
        "d_answer": "1997"
    },
    {
        "question": "Bugungi kunda ta’lim samaradorligini oshirishda qaysi o’qitish texnologiyalaridan ko’proq foydalanilmoqda?",
        "a_answer": "Interfaol uslublar, innovatsion texnologiyalar, pedogogik va axborat texnologiyalari",
        "t_answer": "A",
        "b_answer": "Og’zaki suhbat",
        "c_answer": "Yozma bayon",
        "d_answer": "Muammoli o’qitish"
    },
    {
        "question": "Pedagogik texnologiya nima?",
        "a_answer": "Axborot texnologiyasi bilan bog`liq bo’lib TSO, kompyuter, masofali o’qish va boshqalardan foydalanish",
        "t_answer": "A",
        "b_answer": "Internetdan foydalanish",
        "c_answer": "Faqat kompyuterdan foydalanish",
        "d_answer": "Muammoli o’qitish"
    },
    {
        "question": "Ta’lim islohatlarini amalga oshirishning necha bosqichi ko’rsatilgan?",
        "a_answer": "3",
        "t_answer": "A",
        "b_answer": "4",
        "c_answer": "5",
        "d_answer": "6"
    },
    {
        "question": "Ta’lim isloxatini uchunchi bosqichi qaysi yillarga rejalashtirilgan?",
        "a_answer": "2005 va keyingi yillar",
        "t_answer": "A",
        "b_answer": "1997-2000",
        "c_answer": "1997-2003",
        "d_answer": "1997-2004"
    },
    {
        "question": "Arablarning Ispaniyaga dastlabki bosqini qachon bo’lib o’tdi?",
        "a_answer": "711-714 yillarda",
        "t_answer": "A",
        "b_answer": "618-907 yillarda",
        "c_answer": "610-641 yillarda",
        "d_answer": "820-823 yillarda"
    },
    {
        "question": "843-yil…",
        "a_answer": "Franklar davlatining bo’linishi rasmiylashtirildi",
        "t_answer": "A",
        "b_answer": "Daniyaliklarning Angliyaga hujumi boshlandi",
        "c_answer": "Buyuk Karl imperator deb e’lon qilindi",
        "d_answer": "«Muqaddas Rim imperiyasi» tashkil topdi"
    },
    {
        "question": "Angliyada parlament qachon va qaysi hukmdor davrida chaqirilgan edi?",
        "a_answer": "1265-yil, Simon de Monfor davrida",
        "t_answer": "A",
        "b_answer": "871-yil, Alfred Buyuk davrida",
        "c_answer": "1215-yil, Ioann Yersiz davrida",
        "d_answer": "1272-yil, Eduard I davrida"
    },
    {
        "question": "Fransiyada 1302-yilda paydo bo’lgan umumtabaqaviy kengash qanday nom bilan yuritilgan?",
        "a_answer": "General shtatlar",
        "t_answer": "A",
        "b_answer": "Kortes",
        "c_answer": "Reyxstag",
        "d_answer": "Seym"
    },
    {
        "question": "«Yuz yillik urush» qaysi davlatlar o’rtasida bo’lib o’tdi?",
        "a_answer": "Angliya va Fransiya o’rtasida",
        "t_answer": "A",
        "b_answer": "Germaniya va Angliya o’rtasida",
        "c_answer": "Germaniya va Fransiya o’rtasida",
        "d_answer": "Italiya va Fransiya o’rtasida"
    },
    {
        "question": "Franklar qirolligida hukmronlik qilgan dastlabki sulola nomini ko’rsating.",
        "a_answer": "Merovinglar",
        "t_answer": "A",
        "b_answer": "Karolinglar",
        "c_answer": "Kopetinglar",
        "d_answer": "Valualar"
    },
    {
        "question": "829-yilda Angliya tarixida qanday yirik tarixiy voqea sodir bo’ldi?",
        "a_answer": "anglo-saks qirolliklari yagona davlat bo’lib birlashdilar",
        "t_answer": "A",
        "b_answer": "«buyuk erkinliklar hartiyasi» e’lon qilindi",
        "c_answer": "Vilgelm Bosqinchi boshchiligida Normandlar hujumi boshlandi",
        "d_answer": "Daniyaliklar Angliya hududlarida o’z hukmronliklarini o’rnatdilar"
    },
    {
        "question": "Angliyada birinchi bo’lib cherkovni isloh qilish g’oyasi bilan chiqqan shaxs kim edi?",
        "a_answer": "Jon Viklif",
        "t_answer": "A",
        "b_answer": "Richard I Sheryurak",
        "c_answer": "Tomas Mor",
        "d_answer": "Jon Boll"
    },
    {
        "question": "«Indulgentsiya» nima?",
        "a_answer": "Cherkov ta’sis etgan gunohlardan xalos etuvchi maxsus yorliq",
        "t_answer": "A",
        "b_answer": "Krepostnoylikdan ozod qilinganlikni e’lon qiluvchi yorliq",
        "c_answer": "Ritsarlarga imtiyoz beruvchi yorliq",
        "d_answer": "Dunyoviy hukmdorlar va Rim papalari o’rtasidagi kelishuv hujjatlari"
    },
    {
        "question": "1215-yil Angliyada qirol nomidan baronlar tomonidan tuzilgan «Erkinliklarning buyuk xartiyasi» ingliz qirollaridan qaysi biri davrida qabul qilindi?",
        "a_answer": "Ioann Yersiz",
        "t_answer": "A",
        "b_answer": "Richard Sheryurak",
        "c_answer": "Eduard I",
        "d_answer": "Eduard II"
    },
    {
        "question": "Salib yurishlari boshlanishining sanasini aniqlang.",
        "a_answer": "1096-yil",
        "t_answer": "A",
        "b_answer": "1147-yil",
        "c_answer": "1189-yil",
        "d_answer": "1217-yil"
    },
    {
        "question": "Uot Tayler qo’zg’oloni haqida monografiya yozgan rus olimi?",
        "a_answer": "D.M.Petrushevskiy",
        "t_answer": "A",
        "b_answer": "Y.A.Kosminskiy",
        "c_answer": "V.V.Shtokmar",
        "d_answer": "Y.M.Saprikin"
    },
    {
        "question": "Quyidagilardan Angliyada parlamentning kelib chiqishi masalasiga doir maxsus asarning muallifini toping.",
        "a_answer": "Y.V.Gutnova",
        "t_answer": "A",
        "b_answer": "D.R.Grin",
        "c_answer": "D.M.Trevelyan",
        "d_answer": "V.F.Semenov"
    },
    {
        "question": "G’arbiy Rim imperiyasi qachon quladi?",
        "a_answer": "476-yilda",
        "t_answer": "A",
        "b_answer": "410-yilda",
        "c_answer": "455-yilda",
        "d_answer": "395-yilda"
    },
    {
        "question": "843-yilda imzolangan Verden shartnomasi Yevropada hozirgi qaysi davlatlarining tashkil topishiga asos bo’ladi?",
        "a_answer": "Fransiya, Germaniya, Italiya",
        "t_answer": "A",
        "b_answer": "Angliya, Italiya, Germaniya",
        "c_answer": "Fransiya, Ispaniya, Germaniya",
        "d_answer": "Italiya, Fransiya, Ispaniya"
    },
    {
        "question": "«Benefitsiy» bu…",
        "a_answer": "harbiy xizmatni o’tash sharti bilan bog’liq bo’lgan vorislik mulki",
        "t_answer": "A",
        "b_answer": "dehqonlarning merosiy yer egaligi",
        "c_answer": "ruhoniylarga qirol tomonidan hadya etilgan yerlar",
        "d_answer": "bosib olingan yerlarni feodallarga bo’lib berish"
    },
    {
        "question": "Butun jahon monarxiyasiga asos solish maqsadida agressiv tashqi siyosat olib borgan, Gogenshtaufenlar sulolasi vakilini toping?",
        "a_answer": "Fridrix I Barbarossa",
        "t_answer": "A",
        "b_answer": "Fridrix II Gogenshtaufen",
        "c_answer": "Genrix I Saksonskiy",
        "d_answer": "Karl IV Gabsburg"
    },
    {
        "question": "Bogomillar harakati qachon va qayerda boshlangan edi?",
        "a_answer": "X asrda, Bolgariyada",
        "t_answer": "A",
        "b_answer": "X asrda, Polshada",
        "c_answer": "VIII asrda, Chexiyada",
        "d_answer": "XII asrda, Rossiyada"
    },
    {
        "question": "Papa Grigoriy VII tomonidan ta’sis etilgan, Rim papalarini saylaydigan kengash nomi?",
        "a_answer": "Konklav",
        "t_answer": "A",
        "b_answer": "Konkordat",
        "c_answer": "Kardinal",
        "d_answer": "Kuriya"
    },
    {
        "question": "Feodalizm davrida aholining turli qatlamlari alohida uyushmalarga birlashgan. Savdogarlar uyushmasi nima deb atalgan?",
        "a_answer": "Gildiya",
        "t_answer": "A",
        "b_answer": "Sex",
        "c_answer": "Ierarxiya",
        "d_answer": "Universitet"
    },
    {
        "question": "Polyaklar xristian dinini qachon qabul qilganlar?",
        "a_answer": "966-yilda, Meshko I davrida",
        "t_answer": "A",
        "b_answer": "1025-yilda, Boleslav I Jasur davrida",
        "c_answer": "1058-yilda, Boleslav II davrida",
        "d_answer": "1138-yilda, Boleslav III davrida"
    },
    {
        "question": "Stefan Dushan «Qonunnomasi» yaratilgan sanani toping.",
        "a_answer": "1349-yil",
        "t_answer": "A",
        "b_answer": "1345-yil",
        "c_answer": "1380-yil",
        "d_answer": "1400-yil"
    },
    {
        "question": "Bu tarixiy manbalardan qaysi birida XI asr Angliya xo’jalik tarixiga doir ma’lumotlar keltiriladi?",
        "a_answer": "«Dahshatli sud kitobi»",
        "t_answer": "A",
        "b_answer": "«Eparx kitobi»",
        "c_answer": "«Abbat Irminon poliptigi»",
        "d_answer": "«Buyuk mart ordonansi»"
    },
    {
        "question": "Yigirma ikkita Shimoliy Italiya shaharlari tomonidan tashkil etilgan «Lombardiya liga»si qanday maqsadda tuzilgan edi?",
        "a_answer": "Fridrix I Barbarossaga qarshi",
        "t_answer": "A",
        "b_answer": "Diniy erkinlikka erishish uchun",
        "c_answer": "Kommuna huquqi uchun kurash maqsadida",
        "d_answer": "Ispaniya orqali uyushtirilayotgan arablar hujumiga qarshi"
    },
    {
        "question": "«Papalik hokimiyati quyoshdir, imperatorlarniki esa oydir» so’zlari qaysi Rim papasiga tegishli?",
        "a_answer": "Innokentiy III",
        "t_answer": "A",
        "b_answer": "Urban II",
        "c_answer": "Bonifatsiy VIII",
        "d_answer": "Grigoriy VII"
    },
    {
        "question": "Parijda Eten Marsel boshchiligidagi 1356-1358-yillarda bo’lib o’tgan qo’zg’olon kimga qarshi qaratilganedi?",
        "a_answer": "Frantsiya qiroliga",
        "t_answer": "A",
        "b_answer": "Shahar byurgerlariga",
        "c_answer": "Ingliz bosqinchilariga",
        "d_answer": "Soliq miqdorini oshirib yuborgan shahar patritsiatiga"
    },
    {
        "question": "Rekonkista davrida hal qiluvchi jang qayerda bo’lgan?",
        "a_answer": "Las-Navas de Tolos",
        "t_answer": "A",
        "b_answer": "Toledo",
        "c_answer": "Saragosa",
        "d_answer": "Kordova"
    },
    {
        "question": "Konstantinopoldagi «Avliyo Sofiya» sobori qaysi hukmdor davrida qurilgan?",
        "a_answer": "Imperator Yustinian davrida (527-565 yy)",
        "t_answer": "A",
        "b_answer": "Imperator Arkadiy davrida (395-408 yy)",
        "c_answer": "Imperator Konstantin davrida (306-337 yy)",
        "d_answer": "Imperator Irakliy davrida (610-641 yy)"
    },
    {
        "question": "Kapitalistik munosabatlar elementlari dastlab qaysi mamlakatda paydo bo’lgan?",
        "a_answer": "Italiya",
        "t_answer": "A",
        "b_answer": "Fransiya",
        "c_answer": "Angliya",
        "d_answer": "Germaniya"
    },
    {
        "question": "Samo knyazligi qachon tashkil topgan?",
        "a_answer": "VII asr birinchi yarmida",
        "t_answer": "A",
        "b_answer": "X asr boshida",
        "c_answer": "IX asrda",
        "d_answer": "VIII asr o’rtalarida"
    },
    {
        "question": "Angliyada yetti qirollikning Ekbert boshchiligida dastlabki birlashuvi nechanchi yilda bo’lib o’tadi?",
        "a_answer": "829-yilda",
        "t_answer": "A",
        "b_answer": "832-yilda",
        "c_answer": "848-yilda",
        "d_answer": "896-yilda"
    },
    {
        "question": "Anglo-sakslar qirolligida «Donishmandlar kengashi» qanday nom ostida yuritilgan?",
        "a_answer": "Vitinagemont",
        "t_answer": "A",
        "b_answer": "Tun",
        "c_answer": "Galimot",
        "d_answer": "Eldormen"
    },
    {
        "question": "Qaysi hududda hunarmandchilik va savdo markazi sifatida dastlabki o’rta asr shaharlar paydo bo’ladi?",
        "a_answer": "Italiyada",
        "t_answer": "A",
        "b_answer": "Irlandiyada",
        "c_answer": "Angliyada",
        "d_answer": "Germaniyada"
    },
    {
        "question": "1358-yilda Fransiyada boshlangan Jakeriya qo’zg’oloni yo’lboshchisi kim edi?",
        "a_answer": "Gilom Kal",
        "t_answer": "A",
        "b_answer": "Eten Marsel",
        "c_answer": "Uot Tayler",
        "d_answer": "Jek Ked"
    },
    {
        "question": "1258-yilda Angliyada «Quturgan parlament» tomonidan ishlab chiqilgan yangi konstitutsiya qanday ataldi?",
        "a_answer": "«Oksford proviziyalari»",
        "t_answer": "A",
        "b_answer": "«Vestminster proviziyalari»",
        "c_answer": "«Erkinliklarning buyuk hartiyasi»",
        "d_answer": "«Ishchi qonunlari Ordonansi»"
    },
    {
        "question": "Angliya tarixida «Oq va Qizil atirgullar urushi» deb nom olgan voqea bo’lib o’tgan davrni aniqlang?",
        "a_answer": "1455-1485-yillar",
        "t_answer": "A",
        "b_answer": "1337-1453-yillar",
        "c_answer": "1660-1714-yillar",
        "d_answer": "1485-1503-yillar"
    },
    {
        "question": "Fridrix I Barbarossaga qarshi Shimoliy Italiya shaharlari tashkil etgan harbiy ittifoq qanday atalgan edi?",
        "a_answer": "Lombardiya ligasi",
        "t_answer": "A",
        "b_answer": "Shimoliy Italiya shaharlari ligasi",
        "c_answer": "«Muqaddas Xunta»",
        "d_answer": "«Muqaddas Rim ittifoqi»"
    },
    {
        "question": "O’rta asrlarda Germaniyada imperator saylash huquqiga ega bo’lgan knyazlar qanday ataladi?",
        "a_answer": "Kurfyurist",
        "t_answer": "A",
        "b_answer": "Regent",
        "c_answer": "Birkbeyner",
        "d_answer": "Burgomistr"
    },
    {
        "question": "1348-yilda tashkil etilgan Praga universiteti qaysi chex qiroli nomi bilan bog’liq?",
        "a_answer": "Karl I",
        "t_answer": "A",
        "b_answer": "Vatslav IV",
        "c_answer": "Sigizmund",
        "d_answer": "Ferdinand Gabsburg"
    },
    {
        "question": "O’rta asrlar frantsuz ritsarlik eposi nomini aniqlang.",
        "a_answer": "«Roland haqida qo’shiq»",
        "t_answer": "A",
        "b_answer": "«Sid haqida qo’shiq»",
        "c_answer": "«Nibelunglar haqida qo’shiq»",
        "d_answer": "«Digenis Akrit»"
    },
    {
        "question": "Nikolo Makiavelli qalamiga mansub asar nomini toping.",
        "a_answer": "«Hukmdor»",
        "t_answer": "A",
        "b_answer": "«Yangi Organon»",
        "c_answer": "«Utopiya»",
        "d_answer": "«Quyosh shahri»"
    },
    {
        "question": "«Quraysh burguti» nomini olgan shaxs kim edi?",
        "a_answer": "Abdurahmon I",
        "t_answer": "A",
        "b_answer": "Abdurahmon III",
        "c_answer": "Muoviya",
        "d_answer": "Xalifa Umar"
    },
    {
        "question": "Ispaniyada arablar hukmronligi davrida qaysi shaharlar san’at va fan markazlari sifatida mashhur bo’lgan?",
        "a_answer": "Kordova va Sevilya",
        "t_answer": "A",
        "b_answer": "Palermo va Kastiliya",
        "c_answer": "Aragoniya va Kastiliya",
        "d_answer": "Sevilya va Palermo"
    },
    {
        "question": "«Yuz yillik urush»da tub burilish yasagan voqea?",
        "a_answer": "1429-yildagi Orlean jangi",
        "t_answer": "A",
        "b_answer": "1346-yildagi Kresi yonidagi jang",
        "c_answer": "1356-yildagi Puate yonidagi jang",
        "d_answer": "1415-yildagi Azenkur jangi"
    },
    {
        "question": "O’rta asrlardagi qaysi hukmdor ayol «qonxo’r» degan nom olgandi?",
        "a_answer": "Mariya Tyudor",
        "t_answer": "A",
        "b_answer": "Yekaterina Medichi",
        "c_answer": "Mariya Styuart",
        "d_answer": "Yelizaveta I Tyudor"
    },
    {
        "question": "G’arbiy Yevropada «Keyingi o’rta asrlar» davri nechanchi asrlarni o’z ichiga oladi?",
        "a_answer": "XVI asr va XVII asr boshlari",
        "t_answer": "A",
        "b_answer": "V asr oxiri – XI asr o’rtalari",
        "c_answer": "XI-XVII asr boshlari",
        "d_answer": "V asr oxiri XV asr oxiri"
    },
    {
        "question": "«Ilohiy komediya» asarining muallifi kim?",
        "a_answer": "Dante Aligeri",
        "t_answer": "A",
        "b_answer": "Jovanni Bokkachcho",
        "c_answer": "Francheska Petrarka",
        "d_answer": "Tommazo Kampanella"
    },
    {
        "question": "«Dekameron» asarining muallifi kim?",
        "a_answer": "Jovanni Bokkachcho",
        "t_answer": "A",
        "b_answer": "Aligeri Dante",
        "c_answer": "Francheska Petrarka",
        "d_answer": "Nikkolo Makiavelli"
    },
    {
        "question": "1453-yilda dunyoviy ahamiyatga ega bo’lgan qanday tarixiy voqea sodir bo’ldi?",
        "a_answer": "Vizantiya imperiyasi quladi",
        "t_answer": "A",
        "b_answer": "Amerika kashf qilindi",
        "c_answer": "Germaniya imperiya deb e’lon qilindi",
        "d_answer": "Irlandiya Angliya koloniyasiga aylantirildi"
    },
    {
        "question": "Qadimgi Misr taxtini egallagan, Liviya  sulolasiga  kirgan podshoni ayting?",
        "a_answer": "Sheshonk I",
        "t_answer": "A",
        "b_answer": "Ramzes III",
        "c_answer": "Exnaton",
        "d_answer": "Nexo"
    },
    {
        "question": "Qadimgi Misr kohinlarining maktabi vakillari ilk xudo,  xudolar, odamlar dunyosining o’z ilohiy so’zi   bilan  yaratgan deb qaysi xudoni ko’rsatganlar?",
        "a_answer": "Ptaxni",
        "t_answer": "A",
        "b_answer": "Tefnutni",
        "c_answer": "Neftedani",
        "d_answer": "Nutni"
    },
    {
        "question": "Qaysi fir'avn zamonidan Yangi podsholik davri boshlandi?",
        "a_answer": "Yaxmos",
        "t_answer": "A",
        "b_answer": "Menes",
        "c_answer": "Tutmos І",
        "d_answer": "Sargon"
    },
    {
        "question": "Qadimgi Misrda  fan uch yo`nalishda rivojlandi. Bu yo`nalishlarni belgilang ?",
        "a_answer": "matematika, astronomiya, meditsina",
        "t_answer": "A",
        "b_answer": "matematika, biologiya, adabiyot",
        "c_answer": "fizika, tarix,  astronomiya",
        "d_answer": "medisina, musiqa, tarix"
    },
    {
        "question": "Misrliklarni eng asosiy xudosi bo’lmish quyosh xudosl Ra ning ibodatxonasi qayerda joylashgan?",
        "a_answer": "Geliopolda",
        "t_answer": "A",
        "b_answer": "Persopolda",
        "c_answer": "Kanstantinopolda",
        "d_answer": "Bobilda"
    },
    {
        "question": "«Turin papirusi» deb nomlangan bitikda nimalar to’g'risida bayon qilingan?",
        "a_answer": "Podsholar sulolasi xronologik izchillikda berllgan",
        "t_answer": "A",
        "b_answer": "Tutmos 2 ning zafarli yurishlari haqida bitilgan",
        "c_answer": "Jasadlarni mumiyolash haqida tavsiyalar berilgan",
        "d_answer": "Kalendar tuzish tartibi va qoidalari bitilgan."
    },
    {
        "question": "Qadimgi Misr tibbiyotida ...... inson kasalliklari aniqlangan.",
        "a_answer": "Ko’z qorachig’iga qarab",
        "t_answer": "A",
        "b_answer": "Qon ranggiga qarab",
        "c_answer": "Tonus urishiga qarab",
        "d_answer": "Yuz-ko'ziga qarab"
    },
    {
        "question": "Buddaviylik dini Braxmanizmdan nimasi bilan farqlanadi?",
        "a_answer": "Odamning kastalarga bo'lnmasligi bilan",
        "t_answer": "A",
        "b_answer": "Biron narsaga ishonmasligi bilan",
        "c_answer": "Xudoga sig'inishi bilan",
        "d_answer": "Barcha javoblar to'g'ri"
    },
    {
        "question": "Xitoyda ilk svilizatsiyalar qachon kurtak yoya boshlagan?",
        "a_answer": "Mil. avv. III - II ming yilliklarda",
        "t_answer": "A",
        "b_answer": "Mil. avv. IV - III ming yilliklarda",
        "c_answer": "Mil. avv. V - IV ming yilliklarda",
        "d_answer": "Mil. avv. II - I ming yilliklarda"
    },
    {
        "question": "Memfis shahrining nomi kelib chiqqan xudo?",
        "a_answer": "Xekau-Ptax",
        "t_answer": "A",
        "b_answer": "Fiva",
        "c_answer": "Amon",
        "d_answer": "Karnak"
    },
    {
        "question": "Qadimgi Misr tarixiga oid «Piramida matnlari»  qaysi davrga oid?",
        "a_answer": "er.avv.XXIV-XXII asrlar",
        "t_answer": "A",
        "b_answer": "er. avv. VI-V  asrlarga",
        "c_answer": "eramizning IV-III asrlarga",
        "d_answer": "er. avv. II ming yillikka"
    },
    {
        "question": "Mill. avv. 810-786 yillari Urartu hukmdоri kim bo’lgan:",
        "a_answer": "Mеnua",
        "t_answer": "A",
        "b_answer": "Sarduru",
        "c_answer": "Aramu",
        "d_answer": "Argishti II"
    },
    {
        "question": "Nand sulоlasining asоschisini ko’rsating:",
        "a_answer": "Ugrasеn",
        "t_answer": "A",
        "b_answer": "Bimbasara",
        "c_answer": "Ajatashatru",
        "d_answer": "Chandragupta"
    },
    {
        "question": "Midiyaliklar Kashtariti rahbarligida kimlarga qarshi qo’zg’оlоn ko’targan:",
        "a_answer": "Оssurlarga",
        "t_answer": "A",
        "b_answer": "Urartuga",
        "c_answer": "Lidiyaliklarga",
        "d_answer": "Misrga"
    },
    {
        "question": "Qadimgi Misrda giksоslar hukmrоnligi davrini aniqlang:",
        "a_answer": "Mill. avv. 1710-1580",
        "t_answer": "A",
        "b_answer": "Mill. avv. 1750-1680",
        "c_answer": "Mill. avv. 1810-1750",
        "d_answer": "Mill. avv. 1710-1480"
    },
    {
        "question": "Sоsоniylar davlatining asоschisi kim bo’lgan:",
        "a_answer": "Ardashеr I",
        "t_answer": "A",
        "b_answer": "SHоpur I",
        "c_answer": "Оrоd",
        "d_answer": "Andragоn"
    },
    {
        "question": "Qadimgi Numidiya hоzirgi qaysi davlat hududiga to’g’ri kеladi:",
        "a_answer": "Jazоir",
        "t_answer": "A",
        "b_answer": "Irоq",
        "c_answer": "Misr",
        "d_answer": "Efiоpiya"
    },
    {
        "question": "Suriya urushlari dеb ataluvchi bеshta urush Kichik Оsiyoda qachоn sоdir bo’lgan:",
        "a_answer": "Mill. avv. III asrda",
        "t_answer": "A",
        "b_answer": "Mill. avv. IV asrda",
        "c_answer": "Mill. avv. V asrda",
        "d_answer": "Mill. avv. II asrda"
    },
    {
        "question": "Qadimgi Misrda ijtimоiy tabaqalanish to’g’ri kеtma-kеtligini tоping:",
        "a_answer": "Fir’avn; ayonlar; amaldоrlar va jangchilar; dеhqоnlar va hunarmandlar, qullar",
        "t_answer": "A",
        "b_answer": "Fir’avn; ayonlar; dеhqоnlar va amaldоrlar; jangchilar va hunarmandlar, qullar",
        "c_answer": "Fir’avn; ayonlar; dеhqоnlar va hunarmandlar; jangchilar va amaldоrlar; qullar",
        "d_answer": "Fir’avn; amaldоrlar va jangchilar; ayonlar; dеhqоn va hunarmandlar; qullar"
    },
    {
        "question": "SHan-In davlatining asоschisi kim bo’lgan:",
        "a_answer": "CHеn Tan",
        "t_answer": "A",
        "b_answer": "U Van",
        "c_answer": "YU Van",
        "d_answer": "SHоu Sin"
    },
    {
        "question": "“Хan pоdshоligi tariхi” asarining muallifi kim:",
        "a_answer": "Ban Gu",
        "t_answer": "A",
        "b_answer": "Хau Tu",
        "c_answer": "Sim Tsyan",
        "d_answer": "Van SHu Хе"
    },
    {
        "question": "Хеtt pоdshоligining uzil-kеsil tashkil tоpishi qaysi pоdshо davrida ro’y bеrgan:",
        "a_answer": "Labarna",
        "t_answer": "A",
        "b_answer": "Хattusili",
        "c_answer": "Mursili",
        "d_answer": "Tеlеpin"
    },
    {
        "question": "Yangi Bоbil pоdshоligiga kim asоs sоlgan edi:",
        "a_answer": "Nabоpalasar",
        "t_answer": "A",
        "b_answer": "Nabоnid",
        "c_answer": "Navuхоdоnоsоr II",
        "d_answer": "Valtasar"
    },
    {
        "question": "Qadimgi Misr davlati har jihatdan gullab yashnab, Yaqin SHarqda eng qudratli davlatga aylangan davrni bеlgilab bеring:",
        "a_answer": "12-sulоla davri",
        "t_answer": "A",
        "b_answer": "4-sulоla davri",
        "c_answer": "11-sulоla davri",
        "d_answer": "1-2 sulоlalar davri"
    },
    {
        "question": "“Anabasis” asarining muallifi kim edi:",
        "a_answer": "Ksеnоfоnt",
        "t_answer": "A",
        "b_answer": "Fukidid",
        "c_answer": "Gеrоdоt",
        "d_answer": "Aristоtеl"
    },
    {
        "question": "Sidhartha Gautama qaysi dinning asоschisi hisоblanadi:",
        "a_answer": "Buddizm",
        "t_answer": "A",
        "b_answer": "Mоniylik",
        "c_answer": "Braхmanizm",
        "d_answer": "Хristianlik"
    },
    {
        "question": "“Ulug’ shahanshоh” unvоnini оlgan Parfiya hukmdоri kim edi:",
        "a_answer": "Mitridat II",
        "t_answer": "A",
        "b_answer": "Mitridat I",
        "c_answer": "Оrоd II",
        "d_answer": "Arshak"
    },
    {
        "question": "Mеsоpоtоmiyaga SHimоliy G’arb tоmоndan amоriy qabilalari qachоn bоstirib kеlishganlar:",
        "a_answer": "Mill. avv. II ming yillik bоshlarida",
        "t_answer": "A",
        "b_answer": "Mill. avv. III ming yillik охirlarida",
        "c_answer": "Mill. avv. III ming yillik bоshlarida",
        "d_answer": "Mill. avv. II ming yillik o’rtalarida"
    },
    {
        "question": "“Agushayya haqida dоstоn” qaysi hududda yaratilgan:",
        "a_answer": "Mеsоpоtоmiyada",
        "t_answer": "A",
        "b_answer": "Misrda",
        "c_answer": "Suriya va Finikiyada",
        "d_answer": "Hindistоnda"
    },
    {
        "question": "Ko’klam ma’budasi Tеlеpin qaysi хalqning хudоsi hisоblanadi:",
        "a_answer": "Хеttlar",
        "t_answer": "A",
        "b_answer": "Оssurlar",
        "c_answer": "Urartlar",
        "d_answer": "Falastinliklar"
    },
    {
        "question": "Mill. avv. 1280 yili qaysi davlatlar o’rtasida o’zarо sulh tuziladi:",
        "a_answer": "Misr va Хеttlar o’rtasida",
        "t_answer": "A",
        "b_answer": "Midiya va Lidiya o’rtasida",
        "c_answer": "Bоbil va Оssurlar o’rtasida",
        "d_answer": "Bоbil va Midiya o’rtasida"
    },
    {
        "question": "Aхuramazdani qaysi hukmdоr erоnliklarni birdan bir samоviy tangrisi dеb e’lоn qilgan:",
        "a_answer": "Ksеrks",
        "t_answer": "A",
        "b_answer": "Dоrо I",
        "c_answer": "Kir II",
        "d_answer": "Artaksеrks I"
    },
    {
        "question": "CHandragupta davlatini (Maurya) tasvirlab qaysi yunоn yozuvchisi kitоb yozgan:",
        "a_answer": "Mеgasfеn",
        "t_answer": "A",
        "b_answer": "Manеfоn",
        "c_answer": "Kallimaх",
        "d_answer": "Mеnandr"
    },
    {
        "question": "Qaysi qadimgi davlat faylasuflari charvak dеgan ta’limоt yaratishgan:",
        "a_answer": "Hindistоn",
        "t_answer": "A",
        "b_answer": "Mеsоpatоmiya",
        "c_answer": "Хitоy",
        "d_answer": "Misr"
    },
    {
        "question": "Fan Chun qaysi qo’zg’оlоnning rahbari hisоblanadi:",
        "a_answer": "“Qizil qоshlilar” qo’zg’оlоni",
        "t_answer": "A",
        "b_answer": "“YAshil o’rmоn qo’shinlari” qo’zg’оlоni",
        "c_answer": "Sariq ro’mоlliklar” qo’zg’оlоni",
        "d_answer": "Taypinlar qo’zg’оlоni"
    },
    {
        "question": "Qaysi yildan e’tibоran Mеsоpоtоmiyada kassitlar sulоlasining hukmrоnligi bоshlangan:",
        "a_answer": "Mill. avv. 1595 yil",
        "t_answer": "A",
        "b_answer": "Mill. avv. 1894 yil",
        "c_answer": "Mill. avv. 2109 yil",
        "d_answer": "Mill. avv. 628 yil"
    },
    {
        "question": "Хеtt davlati qaysi hukmdоr davrida Оld Оsiyodagi Buyuk davlatga aylangan:",
        "a_answer": "Mursili II",
        "t_answer": "A",
        "b_answer": "Хattusili",
        "c_answer": "Mursili",
        "d_answer": "Labarna"
    },
    {
        "question": "Qadimgi Karfagen Tir shahri barpo etilgan  yillarni aniqlang?",
        "a_answer": "er.avv. 825  yoki 814 yil",
        "t_answer": "A",
        "b_answer": "er.avv. 823  yoki 811 yil",
        "c_answer": "er.avv. 830 yoki 815 yil",
        "d_answer": "er.avv. 850 yil"
    },
    {
        "question": "Er.avv.  VII   asrda Karfagen tarixida  qanday voqea ro`y berdi?",
        "a_answer": "Karfagen tarixida 200  yil davom etgan  yangi davr boshlandi",
        "t_answer": "A",
        "b_answer": "Karfagen ahamoniylar Eroni bilan aloqa o’rnatdi",
        "c_answer": "Karfagen Pitius  oroliga hujum  qildi",
        "d_answer": "Karfagen g’arbiy o’rtayer dengizidagi Finikiya koloniyalarini markaziga  aylandi"
    },
    {
        "question": "Qadimgi  Misr hududi deb hisoblangan vohani ko’rsating?",
        "a_answer": "birinchi ostonadan boshlanib, Nil deltasini hosil qilgan tor Nil vodiysi",
        "t_answer": "A",
        "b_answer": "Nil vodiysi, Suvaysh bo`yi",
        "c_answer": "Nil deltasini hosil qilgan vodiy",
        "d_answer": "Delta va Tropik Afrika"
    },
    {
        "question": "Yuqori Misr bu-.....",
        "a_answer": "Nil vodiysi",
        "t_answer": "A",
        "b_answer": "Delta",
        "c_answer": "Suriya bilan chegaradosh yerlar",
        "d_answer": "O`rtayer dengizi atroflari"
    },
    {
        "question": "Qaysi impеratоr vafоti bilan Rim impеriyasi ikkiga bo’linib kеtgan edi:",
        "a_answer": "Fеоdоsiy I",
        "t_answer": "A",
        "b_answer": "Valеntinian",
        "c_answer": "Kоnstantin",
        "d_answer": "Fеоdоsiy"
    },
    {
        "question": "Iss yonidagi jangdan so’ng Alеksandr qaysi mamlakat sari оtlandi:",
        "a_answer": "Suriya va Finikiyaga",
        "t_answer": "A",
        "b_answer": "Misrga",
        "c_answer": "Mеssоpоtоmiyaga",
        "d_answer": "Urartuga"
    },
    {
        "question": "3-Rim – Makеdоniya urushi va Pinad jangi hamda Etоliya ittifоqining barham tоpishi qachоn sоdir bo’ldi:",
        "a_answer": "Mill. avv. 171-168 yillar",
        "t_answer": "A",
        "b_answer": "Mill. avv. 200-197 yillar",
        "c_answer": "Mill. avv. 168-163 yillar",
        "d_answer": "Mill. avv. 159-157 yillar"
    },
    {
        "question": "Uchinchi Mеssеniya urushi dеb nоm оlgan ilоtlar qo’zg’оlоni qachоn sоdir bo’lgan:",
        "a_answer": "Mill. avv. 464-455 yillar",
        "t_answer": "A",
        "b_answer": "Mill. avv. 398-392 yillar",
        "c_answer": "Mill. avv. 431-404 yillar",
        "d_answer": "Mill. avv. 451-449 yillar"
    },
    {
        "question": "Ergastеriyalar nima:",
        "a_answer": "Hunarmandchilik ustaхоnalari",
        "t_answer": "A",
        "b_answer": "Erkin dеhqоnlar uyushmasi",
        "c_answer": "Qabila ittifоqi",
        "d_answer": "Оzоd bo’lgan qullar ittifоqi"
    },
    {
        "question": "Mill. avv. 384-322 yillari qaysi yunоn faylasufi yashab ijоd qilgan:",
        "a_answer": "Arastu",
        "t_answer": "A",
        "b_answer": "Sоkrat",
        "c_answer": "Platоn",
        "d_answer": "Dеmоkrit"
    },
    {
        "question": "“SHоh Edip” tragеdiyasining muallifi kim:",
        "a_answer": "Sоfоkl",
        "t_answer": "A",
        "b_answer": "Esхil",
        "c_answer": "Еvripid",
        "d_answer": "Aristоfandir"
    },
    {
        "question": "“Gеrmaniya” asarining muallifi kim:",
        "a_answer": "Tatsit",
        "t_answer": "A",
        "b_answer": "Ptоlеmеy",
        "c_answer": "Strabоn",
        "d_answer": "Pliniy Sеkund"
    },
    {
        "question": "SHaharlarning markaziy maydоnlari qadimda G’arbda nima dеb atalgan:",
        "a_answer": "Fоrum",
        "t_answer": "A",
        "b_answer": "Agоra",
        "c_answer": "CHоrsu",
        "d_answer": "Kvadriga"
    },
    {
        "question": "“Rim abadiy shahar” bitigi qaysi binоda bitilgan:",
        "a_answer": "Rim ibоdatхоnasida",
        "t_answer": "A",
        "b_answer": "Avgust maqbarasida",
        "c_answer": "Pantеоnda",
        "d_answer": "Kоlizеy amfitеatrida"
    },
    {
        "question": "“Yengilmas quyosh” nоmli yangi dinni qaysi impеratоr jоriy etgan:",
        "a_answer": "Avrеlian",
        "t_answer": "A",
        "b_answer": "Prоb",
        "c_answer": "Diоklеtian",
        "d_answer": "Kоnstantin"
    },
    {
        "question": "Rimda “kоlоnlar” dеb kimlarga nisbatan atalgan:",
        "a_answer": "Kichik yеrlarni ijaraga оlgan kishilarga",
        "t_answer": "A",
        "b_answer": "Оzоd qullarga",
        "c_answer": "Uy qullariga",
        "d_answer": "Erkin dеhqоnlarga"
    },
    {
        "question": "Rim istilо qilgan birinchi ellinistik davlat qaysi edi:",
        "a_answer": "Sirakuza",
        "t_answer": "A",
        "b_answer": "Makеdоniya",
        "c_answer": "Pеrgam",
        "d_answer": "Misr"
    },
    {
        "question": "Eramizdan avvalgi 853-yilda Karkar yonidagi  jangda  qaysi xalqlar to`qnashdi?",
        "a_answer": "Osuriyaliklar, arablar",
        "t_answer": "A",
        "b_answer": "xettlar, arablar",
        "c_answer": "arablar, misrliklar",
        "d_answer": "yunonlar,  hindlar"
    },
    {
        "question": "Ilk Koreya davlatini ko’rsating?",
        "a_answer": "Choson",
        "t_answer": "A",
        "b_answer": "Silla",
        "c_answer": "Pekche",
        "d_answer": "Koruge"
    },
    {
        "question": "Qadimgi Koreys  jamiyatida qullar qaysi mamlakatga  sotilgan?",
        "a_answer": "Xitoyda",
        "t_answer": "A",
        "b_answer": "Indoneziyada",
        "c_answer": "Yaponiyada",
        "d_answer": "Hindistonda"
    },
    {
        "question": "Osiyo qit'asidagi barcha mamlakatlar va Pireney yarim  oroli. Qulchilik rivojlanishining Sharqdagi o`ziga xos xususiyatini ko`rsating ?",
        "a_answer": "qullar merosiy mol-mulk sifatida avloddan-avlodga  o`tib tabiiy ravishda ko`payib bordi.",
        "t_answer": "A",
        "b_answer": "qullar faqat urushlar natijasida ko`paydi.",
        "c_answer": "qullar safi qarz uchun qul qilish, qarzdorlik natijasida to`ldirildi.",
        "d_answer": "qullar boshqa mamlakatlardan sotib olindi."
    },
    {
        "question": "Qadimgi Sharqdagi qaysi mamlakatda kishilar arifmetik amallarni ilk bor  o`zlashtirdilar?",
        "a_answer": "misrliklar",
        "t_answer": "A",
        "b_answer": "Falastinda yahudiylar",
        "c_answer": "finikiyaliklar",
        "d_answer": "ossurlar"
    },
    {
        "question": "Quldorlik jamiyati qayerda erta shakllangan?",
        "a_answer": "Mesopotamiyada",
        "t_answer": "A",
        "b_answer": "Kichik Osiyoda",
        "c_answer": "Xitoyda",
        "d_answer": "O`rtayer dengizi mamlakatlarida"
    },
    {
        "question": "Podsho hokimiyati sakral xarakteriga ega bo`lgan hosildorlik  ma'budlari bilan bog'lanib ketgan hududni ko`rsating ?",
        "a_answer": "Misr",
        "t_answer": "A",
        "b_answer": "Hindiston",
        "c_answer": "Xitoy",
        "d_answer": "Qadimgi Sharqning barcha mamlakatlarida"
    },
    {
        "question": "Sivilizatsiyalarni  xronologik ketma-ketlikda  ko`rsating?",
        "a_answer": "Misr sivilizatsiyasi, Mesopotamiya sivilizatsiyasi, Hind sivilizatsiyasi",
        "t_answer": "A",
        "b_answer": "Shumer sivilizatsiyasi, Misr sivilizatsiyasi, Hind sivilizatsiyasi.",
        "c_answer": "Shumer sivilizatsiyasi, Hind sivilizatsiyasi,Misr sivilizatsiyasi.",
        "d_answer": "Misr sivilizasiyasi,Hind sivilizasiyasi,Shumer sivilizatsiyasi."
    },
    {
        "question": "Ibtidoiy jamoa tuzumi yemirilishini sababi ortiqcha  mahsulot paydo  bo`lishidir. Bu nima demakdir ?",
        "a_answer": "ilk ijtimoiy iqtisodiy sharoitlarda yashash uchun zaruriy  ehtiyojdan ko`proq ishlab chiqarilgan mahsulot",
        "t_answer": "A",
        "b_answer": "ishlab chiqaruvchi yoki jamoa tomonidan alohida kishilar ehtiyoji uchun ishlab chiqariladigan mahsulot",
        "c_answer": "jamoa yoki alohida oila tomonidan insonning jismoniy va ma'naviy ehtiyoji uchun yetarlicha mahsulot ishlab chiqarilishi demakdir",
        "d_answer": "dehqonchilik va ovchilik sohasida chorvachilikda qo`shimcha xo`jalik faoliyati jarayonida ishlab chiqariladigan mahsulot"
    },
    {
        "question": "O’rta Osiyo, Hindiston va uzoq sharq mamlakatlari qadimgi tarixi  qaysi vaqtgacha o`rganiladi ?",
        "a_answer": "eramizning III-V asrlarigacha",
        "t_answer": "A",
        "b_answer": "eramizning I-III asrlarigacha",
        "c_answer": "er.avv. IV asrgacha",
        "d_answer": "er.avv. III-I asrlargacha."
    },
    {
        "question": "Nil daryosining uzunligini ko`rsating ?",
        "a_answer": "6700 km",
        "t_answer": "A",
        "b_answer": "4800 km",
        "c_answer": "5000 km",
        "d_answer": "4372 km"
    },
    {
        "question": "Qadimgi Sharqda allyuvial tuproqli vodiylarni ko`rsating ?",
        "a_answer": "Dajla, Frot",
        "t_answer": "A",
        "b_answer": "Nil, Dajla",
        "c_answer": "Sinay, Nubiya",
        "d_answer": "Tavr atrofi"
    },
    {
        "question": "Qadimgi sharqda hukmron sinfning o`ziga xos xususiyatini ko`rsating ?",
        "a_answer": "uning davlat apparati bilan yaqin aloqasi",
        "t_answer": "A",
        "b_answer": "qullarga ega bo`lishi",
        "c_answer": "o`z qo`lida yerlarni to`plashi",
        "d_answer": "janglarda boshliq bo`lishi"
    },
    {
        "question": "Qaysi sharq mamlakatidagi qulchilik klassik qulchilik edi?",
        "a_answer": "hech qaysi mamlakatda",
        "t_answer": "A",
        "b_answer": "Bobilda, Akkadda",
        "c_answer": "Shumerda va Osuriyada",
        "d_answer": "Hindistonda, Xitoyda"
    },
    {
        "question": "Yunonlar boshqaruvida bo’lgan Shimoliy Qora dengizda joylashgan davlatni toping.",
        "a_answer": "Bosfor podsholigi",
        "t_answer": "A",
        "b_answer": "Pergam  podsholigi",
        "c_answer": "Ptolomeylar davlati",
        "d_answer": "Yunon-Baktriya davlati"
    },
    {
        "question": "Nikiy sulhi qachon imzolangan?",
        "a_answer": "Mil.avv. 421-yilda",
        "t_answer": "A",
        "b_answer": "Mil.avv. 431-yilda",
        "c_answer": "Mil.avv. 413-yilda",
        "d_answer": "Mil.avv. 404-yilda"
    },
    {
        "question": "“Rimning ta’sis qilingandan buyongi asarining muallifi kim?",
        "a_answer": "Tit Liviy",
        "t_answer": "A",
        "b_answer": "Tatsit",
        "c_answer": "Sistseron",
        "d_answer": "Plutarx"
    },
    {
        "question": "Kvirit terminining ma’nosi nima?",
        "a_answer": "Rimning to’la huquqli fuqarosi nomi",
        "t_answer": "A",
        "b_answer": "Rim jamoasi nomi",
        "c_answer": "Aslzoda aholi tabaqa nomi",
        "d_answer": "Erkin dehqonlar ittifoqi nomi"
    },
    {
        "question": "Qadimgi Yunonistonda mulkiy senzga asoslangan hokimiyatni kim joriy etgan?",
        "a_answer": "Solon",
        "t_answer": "A",
        "b_answer": "Drakon",
        "c_answer": "Perikl",
        "d_answer": "Demosfen"
    },
    {
        "question": "Ikkinchi Puni urushi qachon bo’lib o’tgan?",
        "a_answer": "Mil.avv. 218-201-yillarda",
        "t_answer": "A",
        "b_answer": "Mil.avv. 431-404-yillarda",
        "c_answer": "Mil.avv. 149-146-yillarda",
        "d_answer": "Mil.avv. 241-218-yillarda"
    },
    {
        "question": "Qaysi tarixchi o’z asarida Peloponnes urushini batafsil yoritgan?",
        "a_answer": "Fukidid",
        "t_answer": "A",
        "b_answer": "Gerodot",
        "c_answer": "Aristofen",
        "d_answer": "Aristofen"
    },
    {
        "question": "Qaysi ibodatxonaning yopilishi Rimda osoyishtalik o’rnatilganligining nishonasi hisoblangan?",
        "a_answer": "Yanus ibodatxonasi",
        "t_answer": "A",
        "b_answer": "Zevs ibodatxonasi",
        "c_answer": "Olimp ibodatxonasi",
        "d_answer": "Parfenon ibodatxonasi"
    },
    {
        "question": "Rimda “dominat” tartibini o’rnatgan imperator kim edi?",
        "a_answer": "Diokletian",
        "t_answer": "A",
        "b_answer": "Oktavian Avgust",
        "c_answer": "Yuliy Sezar",
        "d_answer": "Konstantin"
    },
    {
        "question": "“Ellinizm” tushunchasini birinchi qaysi tarixchi qo’llagan?",
        "a_answer": "Drayzen",
        "t_answer": "A",
        "b_answer": "A.Evans",
        "c_answer": "K.G. Myuller",
        "d_answer": "D.Krot"
    },
    {
        "question": "Qadimgi Yunonistonda mil.avv. 509-yilda kim tomonidan islohot o’tkazilgan?",
        "a_answer": "Klisfen",
        "t_answer": "A",
        "b_answer": "Korneliy Sulla",
        "c_answer": "Demosfen",
        "d_answer": "Perikl"
    },
    {
        "question": "Qadimgi Yunonistonda eng katta qul bozori qayerda joylashgan?",
        "a_answer": "Xios orolida",
        "t_answer": "A",
        "b_answer": "Krit orolida",
        "c_answer": "Demos orolida",
        "d_answer": "Kiklada orolida"
    },
    {
        "question": "Yunonistonda Gomer davri qaysi asrga to’g’ri keladi?",
        "a_answer": "Mil.avv. XI-IX asrlar",
        "t_answer": "A",
        "b_answer": "Mil.avv. IX-VIII asrlar",
        "c_answer": "Mil.avv. VII-IV asrlar",
        "d_answer": "Mil.avv. XI-VIII asrlar"
    },
    {
        "question": "“Mehnat va kunlar” asarining muallifi kim?",
        "a_answer": "Gesiod",
        "t_answer": "A",
        "b_answer": "Geraklit",
        "c_answer": "Anaksiman",
        "d_answer": "Arxilot"
    },
    {
        "question": "Afinada yangi davlat organi Buleni kim tuzgan?",
        "a_answer": "Solon",
        "t_answer": "A",
        "b_answer": "Drakont",
        "c_answer": "Pisistrat",
        "d_answer": "Klisfen"
    },
    {
        "question": "O’z podsholigini senatga va Rim xalqiga topshirgan hukmdorni aniqlang",
        "a_answer": "Pergam podshosi Attal III",
        "t_answer": "A",
        "b_answer": "Pergam podshosi Attal II",
        "c_answer": "Makedoniyalik Andrisk",
        "d_answer": "Salavkiylar podshosi Antiox III"
    },
    {
        "question": "Yunonistonni Rimdan ozod deb e’lon qilgan Rim imperotori kim edi?",
        "a_answer": "Neron",
        "t_answer": "A",
        "b_answer": "Kavdiy",
        "c_answer": "Oton",
        "d_answer": "Vespasian"
    },
    {
        "question": "Rimda “osyishtalikni tiklovchi” degan faxriy nom olgan imperatorni aniqlang",
        "a_answer": "Avrelian",
        "t_answer": "A",
        "b_answer": "Oktavian Avgust",
        "c_answer": "Sezar",
        "d_answer": "Prob"
    },
    {
        "question": "Rim shahri necha tepalikda joylashgan?",
        "a_answer": "5 ta",
        "t_answer": "A",
        "b_answer": "6 ta",
        "c_answer": "7 ta",
        "d_answer": "8 ta"
    },
    {
        "question": "Rim istilo qilgan birinchi ellinistik davlat qaysi edi?",
        "a_answer": "Sirakuza",
        "t_answer": "A",
        "b_answer": "Makedoniya",
        "c_answer": "Pergam",
        "d_answer": "Parfiya"
    },
    {
        "question": "Spartada pella nima?",
        "a_answer": "Xalq yig’ini",
        "t_answer": "A",
        "b_answer": "Zodagon tabaqalar",
        "c_answer": "Urug’lar uyushmasi",
        "d_answer": "Hunarmandlar uyushmasi"
    },
    {
        "question": "Spartada hunarmandchilik bilan asosan kimlar shug’ullangan?",
        "a_answer": "Perieklar",
        "t_answer": "A",
        "b_answer": "Fiditiya",
        "c_answer": "Basiley",
        "d_answer": "Vasiylar"
    },
    {
        "question": "Spartada aristokratlar davlati boshqaruvida asosiy rolni kimlar o’ynagan?",
        "a_answer": "Gerusiya va eforlar",
        "t_answer": "A",
        "b_answer": "Basiley yoki arxigeylar",
        "c_answer": "Evripoitid va Agiad urug’idan chiqqan podsholar",
        "d_answer": "Eforlar va arxagetlar"
    },
    {
        "question": "Solonning tarjimaiy holini kim yozgan?",
        "a_answer": "Plutarx",
        "t_answer": "A",
        "b_answer": "Fukidid",
        "c_answer": "Gerodot",
        "d_answer": "Polibiy"
    },
    {
        "question": "Apennin yarimorolida etrusklar jamiyatining gullagan davri qachon sodir bo’lgan?",
        "a_answer": "Mil.avv. VII-VI asrlar",
        "t_answer": "A",
        "b_answer": "Mil.avv. VII-IV asrlar",
        "c_answer": "Mil.avv. VII-V asrlar",
        "d_answer": "Mil.avv. VI-V asrlar"
    },
    {
        "question": "Yugurta urushi qaysi yillar mobaynida bo’lib o’tgan?",
        "a_answer": "Mil.avv. 111-105-yillar",
        "t_answer": "A",
        "b_answer": "Mil.avv. 111-106-yillar",
        "c_answer": "Mil.avv. 111-108-yillar",
        "d_answer": "Mil.avv. 111-104-yillar"
    },
    {
        "question": "Rim Senati tomonidan Vatan otasi va Rimning ikkinchi asoschisi degan unvon qaysi sarkardaga berilgan?",
        "a_answer": "Gay Mariy",
        "t_answer": "A",
        "b_answer": "Korneliy Sulla",
        "c_answer": "Appuliy Saturnin",
        "d_answer": "Appuliy Saturnin"
    },
    {
        "question": "Rimda retorlar kim bo’lgan?",
        "a_answer": "Notiqlik san’atidan dars beruvchilar",
        "t_answer": "A",
        "b_answer": "Kohinlar",
        "c_answer": "Muzikantlar",
        "d_answer": "Kutubxonachilar"
    },
    {
        "question": "Rimda legatlar kimlar bo’lishgan?",
        "a_answer": "Viloyat noiblari",
        "t_answer": "A",
        "b_answer": "Harbiy hizmatdan bo’shaganlar",
        "c_answer": "Harbiy hizmatdan bo’shaganlar",
        "d_answer": "G’alla tarqatuvchilar"
    },
    {
        "question": "Makedoniya qo’shinining faxri bo’lgan harbiy qism?",
        "a_answer": "Suvoriy getariylar",
        "t_answer": "A",
        "b_answer": "yunonlar",
        "c_answer": "antipatrlar",
        "d_answer": "diadohlar"
    },
    {
        "question": "Makedoniyalik Iskandar byustini yaratgan haykaltarosh kim?",
        "a_answer": "Lisipp",
        "t_answer": "A",
        "b_answer": "Miron",
        "c_answer": "Fidiy",
        "d_answer": "Praksitel"
    },
    {
        "question": "Birinchi mashhur yunon rassomi kim bo’lgan?",
        "a_answer": "Poliklet",
        "t_answer": "A",
        "b_answer": "Appolodor",
        "c_answer": "Fukidid",
        "d_answer": "Ktesiy"
    },
    {
        "question": "Arxivshunoslik fani nimani o’rganadi?",
        "a_answer": "Arxiv ishi tarixi va amaliyoti nazariyasini.",
        "t_answer": "A",
        "b_answer": "Tarixshunoslikni.",
        "c_answer": "Manbashunoslikni",
        "d_answer": "Arxeologiyani"
    },
    {
        "question": "XIX asr ikkinchi XX asr boshlari Turkiston tarixiga oid muhim manbani ko’rsating:",
        "a_answer": "Turkiston to’plami.",
        "t_answer": "A",
        "b_answer": "Tuproqqala xaroblari xorazmshoxlarga oid arxivlar.",
        "c_answer": "Mug’ tog’idan topilgan Divashtich arxivi.",
        "d_answer": "Buxoroda Abu Ali Ibn Sino foydalangan arxiv kutubxona."
    },
    {
        "question": "Arxeografiya nima degani:",
        "a_answer": "Tarixiy manbalarni nashr ettirish.",
        "t_answer": "A",
        "b_answer": "Arxeologiya fani uslubiyati.",
        "c_answer": "Qadimgi yozuvlarni o’rkazish va o’qish.",
        "d_answer": "Halqlarning urf-odatlarini o’rkazish."
    },
    {
        "question": "Xiva xonlari arxivini kim birinchi bo’lib o’rgangan:",
        "a_answer": "P.P. Ivanov,",
        "t_answer": "A",
        "b_answer": "D.I. Nechkin",
        "c_answer": "V.N. Kucherboev",
        "d_answer": "A.L. Trotskaya"
    },
    {
        "question": "Samarqand viloyati davlat arxivi o’z faoliyatini qachon boshlangan:",
        "a_answer": "1921 yil dekabr",
        "t_answer": "A",
        "b_answer": "1918 y",
        "c_answer": "1921 yil mart",
        "d_answer": "1924 y"
    },
    {
        "question": "O’zbekiston Respublikasi Markaziy Davlat arxivi o’tmishida qanday nomlangan:",
        "a_answer": "SGA UzSSR",
        "t_answer": "A",
        "b_answer": "O’zbekiston SSR Markaziy Davlat arxivi.",
        "c_answer": "Bunday arxiv bo’lmagan.",
        "d_answer": "O’zbekiston Kommunistik partiyasi arxivi."
    },
    {
        "question": "«O’zbekiston tarixini o’rganishda arxiv manbalaridan foydalanish» o’quv qo’llanmasining muallifini bilasizmi:",
        "a_answer": "Jumaboy Raximov",
        "t_answer": "A",
        "b_answer": "Bo’riboy Axmedov",
        "c_answer": "Ashraf Axmedov",
        "d_answer": "Axmadali Askarov"
    },
    {
        "question": "Arxivshnoslikni o’rganish uchun zarur bo’lgan fanlardan qaysilarini bilasiz:",
        "a_answer": "Epigrafika va Numizmatika Poleografiya, diplomatika",
        "t_answer": "A",
        "b_answer": "Poleografiya, diplomatika, poleozoologiya",
        "c_answer": "Sfragistika va geraldika, ximiya",
        "d_answer": "Epigrafika va Numizmatika, astronomiya"
    },
    {
        "question": "Shaxsiy arxiv fondi deganda nimani tushunasiz:",
        "a_answer": "Shaxsiy, oilaviy va avlod tarixini yorituvchi xujjatlar.",
        "t_answer": "A",
        "b_answer": "Korxona, tashkilot tarixi.",
        "c_answer": "Shaxs tarixini yorituvchi xujjatlar.",
        "d_answer": "Oila tarixini yorituvchi xujjatlar."
    },
    {
        "question": "Arxivshunoslikda delo nima degani:",
        "a_answer": "Hujjatlar saqlanadigan maxsus g’ilof.",
        "t_answer": "A",
        "b_answer": "Oliy o’quv yurtini bitirganligi haqida hujjat.",
        "c_answer": "O’rta maktabni bitirganligi haqida hujjat.",
        "d_answer": "Faxriy unvon berilganligi haqida hujjat."
    },
    {
        "question": "Katalog tushunchasi qaysi tildan olingan bo’lib, qanday ma’noni anglatadi:",
        "a_answer": "Grek tildan, ruyxat",
        "t_answer": "A",
        "b_answer": "lotin tilidan, daftar",
        "c_answer": "Rus tilidan, varaq",
        "d_answer": "Ingliz tilidan, saxifa"
    },
    {
        "question": "Arxivarus kim:",
        "a_answer": "hujjatlarni yig’ish va uni o’rganish bilan shug’ullanuvchi xodim.",
        "t_answer": "A",
        "b_answer": "Arxivshunos",
        "c_answer": "o’qituvchi",
        "d_answer": "Tarbiyachi."
    },
    {
        "question": "SGAOR bugun qanday nomlanadi:",
        "a_answer": "Davlat bosh arxivi",
        "t_answer": "A",
        "b_answer": "Eng yangi zamon xujjatlarini saqlash va o’rganishning Rossiyadagi markazi",
        "c_answer": "Rossiya federatsiyasi davlat arxivi",
        "d_answer": "Arxiv"
    },
    {
        "question": "Necha xil ixtisoslashgan muzey turlari mavjud:",
        "a_answer": "Olti xil",
        "t_answer": "A",
        "b_answer": "Besh xil",
        "c_answer": "Ikki xil",
        "d_answer": "To’rt xil"
    },
    {
        "question": "Arxiv tashkilotlarida qanday ish rejalari tuzilishi mumkin:",
        "a_answer": "Muddatli va mavzu bo’yicha",
        "t_answer": "A",
        "b_answer": "Faqat mavzu bo’yicha",
        "c_answer": "Ishrejasi tuzilmaydi",
        "d_answer": "Faqat mudatli"
    },
    {
        "question": "Arxiv tashkiloti qanday turdagi orgonga xisobotlar topshiradi:",
        "a_answer": "Yuqori arxiv tashkilotlari va O’zbekiston istiqbolini belgilash va statistika boshqarmasiga",
        "t_answer": "A",
        "b_answer": "Viloyat xokimligiga",
        "c_answer": "O’zbekiston Oliy Majlisiga",
        "d_answer": "Vazirlar Mahkamasiga"
    },
    {
        "question": "Andijon viloyati davlat arxivi qachon tashkil topgan:",
        "a_answer": "1943 y",
        "t_answer": "A",
        "b_answer": "1953 y",
        "c_answer": "1963 y",
        "d_answer": "1973 y"
    },
    {
        "question": "XIX asr 2 yarmi XX asr boshlari Turkiston tarixiga oid muhim manbani ko’rsating:",
        "a_answer": "Turkiston to’plami",
        "t_answer": "A",
        "b_answer": "Tupoqqal’adan topilgan arxiv xujjatlari",
        "c_answer": "Mug’ tog’idan topilgan Divashtich arxivi",
        "d_answer": "Buxoradagi Ibn Sino foydalangan arxiv xujjatlari"
    },
    {
        "question": "O’zbekistonda arxiv tashkilotlari tizimi qanday:",
        "a_answer": "Markaziy davlat, viloyat va tuman arxivlari",
        "t_answer": "A",
        "b_answer": "Markaziy davlat arxivi.",
        "c_answer": "Markaziy davlat va viloyat arxivi",
        "d_answer": "Markaziy davlat va tuman arxivlari"
    },
    {
        "question": "Davlat arxivlarida fondlar qanday muddatlarda tekshiriladi:",
        "a_answer": "5 yilda, 10 yilda, 15 yilda",
        "t_answer": "A",
        "b_answer": "Bir nusxali nodir xujjatlar besh yilda bir marta",
        "c_answer": "Bir kategoriyali fondlar 10 yilda bir marta",
        "d_answer": "Bir va uch kategoriyali fondlar 15 yilda bir marta"
    },
    {
        "question": "Arxiv so’zining ma’nosini aniqlang:",
        "a_answer": "xujjatlarni saqlash bilan shug’ulanadigan muassasa",
        "t_answer": "A",
        "b_answer": "lotincha-ilmiy unvon",
        "c_answer": "Inglizcha-bino",
        "d_answer": "Grekcha-xisobat"
    },
    {
        "question": "Vaqf nima:",
        "a_answer": "Arabcha-musulmon qonun qoidalariga muvofiq davlat va ayrim kishilar tamonidan din va xayirli maqsadlar yo’lida ajratilgan mol-mulk",
        "t_answer": "A",
        "b_answer": "Xitoycha-intizom ustavi",
        "c_answer": "Arabcha-muayan ma’lumotlarni to’plash uchun tuzilgan savollar ro’yxati",
        "d_answer": "Lotincha-qarzga olingan muayan miqdordagi pulni belgilangan muddatda to’lash"
    },
    {
        "question": "O’zbekiston Respublikasi davlat arxivi qachon tashkil etilgan:",
        "a_answer": "1931 y",
        "t_answer": "A",
        "b_answer": "1917 y",
        "c_answer": "1924 y",
        "d_answer": "1936 y"
    },
    {
        "question": "O’zbekiston Respublikasi davlat ilmiy-texnika va meditsinaxujjatlari arxivi qachon tashkil etildi:",
        "a_answer": "1962 y",
        "t_answer": "A",
        "b_answer": "1968 y",
        "c_answer": "1974 y",
        "d_answer": "1982 y"
    },
    {
        "question": "O’zbekiston Respublikasi kinofoto-xujjatlari arxivi nechanchi nechanchi yilda tashkil topdi:",
        "a_answer": "1943 y",
        "t_answer": "A",
        "b_answer": "1926 y",
        "c_answer": "1967 y",
        "d_answer": "1978 y"
    },
    {
        "question": "1924 yilda tashkil etilgan Amudaryo viloyati arxivi hozirda qanday nom bilan ataladi:",
        "a_answer": "Qoraqolpoqiston Respublikasi davlat arxivi",
        "t_answer": "A",
        "b_answer": "Xorazm viloyati davlat arxivi",
        "c_answer": "Xiva xonligining maxsus arxivi",
        "d_answer": "Bu arxiv xujjatlar Moskvaga olib ketilgandan keyin tugatilgan"
    },
    {
        "question": "Jizzax viloyati davlat arxivi qvchon tashkil etildi:",
        "a_answer": "1973 y",
        "t_answer": "A",
        "b_answer": "1974 y",
        "c_answer": "1976 y",
        "d_answer": "1979 y"
    },
    {
        "question": "Xorazm viloyati davlat arxivi qachon tashkil etilgan:",
        "a_answer": "1926 y",
        "t_answer": "A",
        "b_answer": "1917 y",
        "c_answer": "1924 y",
        "d_answer": "1932 y"
    },
    {
        "question": "Farg’ona viloyati davlat arxivi qachon tashkil etilgan:",
        "a_answer": "1925 y",
        "t_answer": "A",
        "b_answer": "1917 y",
        "c_answer": "1932 y",
        "d_answer": "1936 y"
    },
    {
        "question": "Toshkent viloyati davlat arxivi qachon tashkil etilgan:",
        "a_answer": "1938 y",
        "t_answer": "A",
        "b_answer": "1948 y",
        "c_answer": "1959 y",
        "d_answer": "1968 y"
    },
    {
        "question": "Surxondaryo viloyati davlat arxivi qachon tashkil etilgan:",
        "a_answer": "1941 y",
        "t_answer": "A",
        "b_answer": "1926 y",
        "c_answer": "1934 y",
        "d_answer": "1961 y"
    },
    {
        "question": "Namangan viloyati davlat arxivi qachon tashkil etilgan:",
        "a_answer": "1936 y",
        "t_answer": "A",
        "b_answer": "1917 y",
        "c_answer": "1924 y",
        "d_answer": "1952 y"
    },
    {
        "question": "Qashqadaryo viloyati davlat arxivi qachon tashkil etilgan:",
        "a_answer": "1943y",
        "t_answer": "A",
        "b_answer": "1917 y",
        "c_answer": "1923 y",
        "d_answer": "1936 y"
    },
    {
        "question": "Buxora viloyati davlat arxivi qachon tashkil etilgan:",
        "a_answer": "1925 y",
        "t_answer": "A",
        "b_answer": "1917 y",
        "c_answer": "1936 y",
        "d_answer": "1943 y"
    },
    {
        "question": "Andijon viloyati davlat arxivi qachon tashkil etilgan:",
        "a_answer": "1943y",
        "t_answer": "A",
        "b_answer": "1917 y",
        "c_answer": "1923 y",
        "d_answer": "1936 y"
    },
    {
        "question": "Arxiv ishi tarixi va amaliyoti nazariyasini qanday fan o’rganadi",
        "a_answer": "Arxivshunoslik",
        "t_answer": "A",
        "b_answer": "Arxeologiya",
        "c_answer": "Siyosatshunoslik",
        "d_answer": "Aholishunoslik"
    },
    {
        "question": "1943 yilda qaysi viloyatda arxiv tashkil etilgan:",
        "a_answer": "Andijon",
        "t_answer": "A",
        "b_answer": "Buxora",
        "c_answer": "Farg’ona",
        "d_answer": "Toshkent"
    },
    {
        "question": "1943 yilda O’zbekiston Respublikasida qanday arxiv tashkil etilgan:",
        "a_answer": "Kino-foto hujjatlar",
        "t_answer": "A",
        "b_answer": "Qadimiy qo’lyozmalar",
        "c_answer": "Tuman arxivlari",
        "d_answer": "Viloyat arxivlari"
    },
    {
        "question": "1938 yilda qaysi viloyat arxivlari tashkil etilagan:",
        "a_answer": "Toshkent",
        "t_answer": "A",
        "b_answer": "Samarqand",
        "c_answer": "Buxora",
        "d_answer": "Jizzax"
    },
    {
        "question": "1941 yilda qaysi viloyat arxivi tashkil etilgan:",
        "a_answer": "Surxondaryo",
        "t_answer": "A",
        "b_answer": "Namangan",
        "c_answer": "Farqona",
        "d_answer": "Jizzax"
    },
    {
        "question": "O’zbekistonda arxivshunosltk fani bo’yicha o’quv-qo’llanma yozgan muallifni aniqlang:",
        "a_answer": "I. Alimov",
        "t_answer": "A",
        "b_answer": "J. Raximov",
        "c_answer": "G Hidoyatov",
        "d_answer": "N. Norqulov"
    },
    {
        "question": "Arxivshunoslik 2005 yil o’quv-qo’llanmasining muallifini toping:",
        "a_answer": "I. Alimov",
        "t_answer": "A",
        "b_answer": "D. Alimova",
        "c_answer": "E. Karimov",
        "d_answer": "Sh. Pidaev"
    },
    {
        "question": "Arxiv atamasining ma’nosini toping:",
        "a_answer": "Hukumat binosi",
        "t_answer": "A",
        "b_answer": "Saroy",
        "c_answer": "Vazirlar mahkamasi",
        "d_answer": "Shaqar maqkamasi"
    },
    {
        "question": "O’zbekiston Respublikasi «Arxivlar to’g’risidagi» qonun qachon qabul qilangan:",
        "a_answer": "1999y 15 aprel",
        "t_answer": "A",
        "b_answer": "1998 y 14 may",
        "c_answer": "2001 y 5 mart",
        "d_answer": "2005 y 4 iyun"
    },
    {
        "question": "Milliy arxiv fondi nima:",
        "a_answer": "Davlat va xususiy arxiv fondlari",
        "t_answer": "A",
        "b_answer": "Davlat arxiv fondlari",
        "c_answer": "Xususiy arxivlar",
        "d_answer": "Idora arxivlari."
    },
    {
        "question": "Arxivarius kim:",
        "a_answer": "Arxiv xodimi",
        "t_answer": "A",
        "b_answer": "Arxeolog olim",
        "c_answer": "Muzey xodimi",
        "d_answer": "Ilmiy xodim"
    },
    {
        "question": "Arxivshunoslik fani qaysi qismlardan iborat:",
        "a_answer": "Arxiv ishi tarixi, nazariyasi, arxiografiya",
        "t_answer": "A",
        "b_answer": "Arxiv toshkilotlari tarixi",
        "c_answer": "Arxiv amaliyoti nazariyasi",
        "d_answer": "Arxeografiya"
    },
    {
        "question": "O’zbekiston tarixini o’rganishda arxiv manbalaridan foydalanish» o’quv qo’llanmasining muallifini bilasizmi:",
        "a_answer": "Jumaboy Raximov",
        "t_answer": "A",
        "b_answer": "Bo’riboy Axmedov",
        "c_answer": "Ashraf Axmedov",
        "d_answer": "Axmadali Askarov"
    },
    {
        "question": "Muzeyshunoslik fanining tekshiruv ob’ekti nima bilan bog’liq:",
        "a_answer": "Fanning metodologiyasi",
        "t_answer": "A",
        "b_answer": "Muzeyning ichki faoliyati",
        "c_answer": "Muzey ishi",
        "d_answer": "Muzeyografiya"
    },
    {
        "question": "Amaliy muzeyshunoslik qanday rivojlandi",
        "a_answer": "Muzey ishi amaliyoti bilan",
        "t_answer": "A",
        "b_answer": "Maxsus usul bilan",
        "c_answer": "Ilmiy metodologiya bilan",
        "d_answer": "Foiz ishlari bilan"
    },
    {
        "question": "Amaliy muzeyshunoslikning bo’limlari qaysi:",
        "a_answer": "Ilmiy, boshqarish va texnikaviy",
        "t_answer": "A",
        "b_answer": "Ilmiy va boshqarish",
        "c_answer": "Ilmiy va texnikaviy",
        "d_answer": "O’qish bo’limi"
    },
    {
        "question": "Muzeyshunoslik o’z muammosida nimalarni yoritadi:",
        "a_answer": "Muzey ishi va nazariyasini",
        "t_answer": "A",
        "b_answer": "Muzey ishini",
        "c_answer": "Muzey narsasini",
        "d_answer": "Ko’rgazma va ekspozitsiyalarni, muzey faoliyatini"
    },
    {
        "question": "Muzey ishiga nimalar kiradi:",
        "a_answer": "Muzey siyosati va qonunshunosligi, kadrlar tayyorlash",
        "t_answer": "A",
        "b_answer": "Yodgorliklarni nazorat qilish",
        "c_answer": "Muzeyshunoslik",
        "d_answer": "Muzey fondlari"
    },
    {
        "question": "Muzeyning ijtimoiy faoliyati nima bilan belgilanadi:",
        "a_answer": "Muzey ishi",
        "t_answer": "A",
        "b_answer": "Muzeyshunoslik",
        "c_answer": "Muzeografiya",
        "d_answer": "Ilmiy tekshiruvda"
    },
    {
        "question": "Muzeyning maxsus faoliyatini o’rganishning necha xil yo’li bor:",
        "a_answer": "3 xil",
        "t_answer": "A",
        "b_answer": "5 xil",
        "c_answer": "2 xil",
        "d_answer": "4 xil"
    },
    {
        "question": "Muzeyshunoslik qaysi fanlar bilan aloqada:",
        "a_answer": "Gumanitar va tabiiy",
        "t_answer": "A",
        "b_answer": "Tarix va arxeologiya, etnografiya",
        "c_answer": "San’atshunoslik, madaniyatshunoslik",
        "d_answer": "Ximiya, biologiya"
    },
    {
        "question": "Go’ri Amir maqbarasi qachon qurila boshlagan:",
        "a_answer": "1403 y",
        "t_answer": "A",
        "b_answer": "1400 y",
        "c_answer": "1395 y",
        "d_answer": "1390 y"
    },
    {
        "question": "Ulug’bek rasadxonasining qurilgan yillari:",
        "a_answer": "1428-1429 y",
        "t_answer": "A",
        "b_answer": "1425-1426 y",
        "c_answer": "1430-1435 y",
        "d_answer": "1440-1441 y"
    },
    {
        "question": "Muzey kommunikatsiyasining asosiy markazi nima:",
        "a_answer": "Ekspozitsion ko’rgazma faoliyati",
        "t_answer": "A",
        "b_answer": "Texnikaviy usul",
        "c_answer": "Muzey ishi tarixi",
        "d_answer": "Amaliy muzeyshunoslik"
    },
    {
        "question": "Muzey manbashunosligining asosiy izlanish ob’ekti nima:",
        "a_answer": "Muzey predmetlari",
        "t_answer": "A",
        "b_answer": "Muzey amaliyoti",
        "c_answer": "Texnika faoliyati",
        "d_answer": "Ilmiy usul"
    },
    {
        "question": "Hujjatlarni nazariyasi nimani o’rganadi:",
        "a_answer": "Muzey xarakterini",
        "t_answer": "A",
        "b_answer": "Texnikani",
        "c_answer": "manbashunoslikni",
        "d_answer": "Predmetlarni"
    },
    {
        "question": "Muzey bilishning ikkinchi pog’onasi nima bilan bog’langan:",
        "a_answer": "Ilmiy fond ishlari nazariyasi bilan",
        "t_answer": "A",
        "b_answer": "Fan",
        "c_answer": "Texnika",
        "d_answer": "Hujjatlashtirish nazariyasi"
    },
    {
        "question": "Muzeyning asosiy ishlash turini nima aniqlaydi:",
        "a_answer": "Ixtisos",
        "t_answer": "A",
        "b_answer": "Amaliyot",
        "c_answer": "Kommunikatsiya",
        "d_answer": "Hujjatlashtirish"
    },
    {
        "question": "Ulug’bek rasadxonasining topilgan yili:",
        "a_answer": "1908y.",
        "t_answer": "A",
        "b_answer": "1900 y.",
        "c_answer": "1917 y.",
        "d_answer": "1907 y."
    },
    {
        "question": "Ishratxonaning qurilgan yili:",
        "a_answer": "1464 y.",
        "t_answer": "A",
        "b_answer": "1405 y.",
        "c_answer": "1400 y.",
        "d_answer": "1445 y."
    },
    {
        "question": "Sher-Dor madrasasining asosiy quruvchisi kim bo’lgan:",
        "a_answer": "Abdulla Jabbor",
        "t_answer": "A",
        "b_answer": "Ali Qushchi",
        "c_answer": "Bahodir Yalangto’sh",
        "d_answer": "Samarqandiy"
    },
    {
        "question": "Tilla Kori madrasasining qurilgan yillari:",
        "a_answer": "1646-47 yy.",
        "t_answer": "A",
        "b_answer": "1650-60 yy.",
        "c_answer": "1600 y.",
        "d_answer": "1700 y."
    },
    {
        "question": "Samarqandda Ulug’bekning hukmronlik yillari:",
        "a_answer": "1409-1449yy.",
        "t_answer": "A",
        "b_answer": "1405-1420yy.",
        "c_answer": "1404-1440",
        "d_answer": "1410-1440 yy."
    },
    {
        "question": "Metodik izlanishlarning qaysi usullari bor:",
        "a_answer": "Umumiy va maxsus usul",
        "t_answer": "A",
        "b_answer": "Amaliy usul",
        "c_answer": "Texnikaviy usul",
        "d_answer": "Boshqaruv usuli"
    },
    {
        "question": "Muzeyining nechta asosiy sotsial vazifalari bor:",
        "a_answer": "4 ta",
        "t_answer": "A",
        "b_answer": "6 ta",
        "c_answer": "8 ta",
        "d_answer": "3 ta"
    },
    {
        "question": "Muzeyshunoslik predmetining asosiy maqsadi:",
        "a_answer": "Manbalarni  o’rganish",
        "t_answer": "A",
        "b_answer": "Manbalari xujatlashtirish",
        "c_answer": "Muzeylar tashkil etish",
        "d_answer": "Ko’rgazmalar tashkil etish"
    },
    {
        "question": "Bibi-Xonim jome’ masjidi qaysi yillari qurilgan?",
        "a_answer": "1399-1404 y",
        "t_answer": "A",
        "b_answer": "1440 y",
        "c_answer": "1390-95 y",
        "d_answer": "1380-85 y"
    },
    {
        "question": "Go’ri Amir maqbarasi Amir Temurning qaerga yurishi vaqtida qurilgan:",
        "a_answer": "Kichik Osiyoda",
        "t_answer": "A",
        "b_answer": "Xindistonda",
        "c_answer": "Turkiyada",
        "d_answer": "Armanistonda"
    },
    {
        "question": "Ulugbekmadrasasinechanchiyillarqurilgan:",
        "a_answer": "1417-1420 y",
        "t_answer": "A",
        "b_answer": "1410-1412 y",
        "c_answer": "1430-1435 y",
        "d_answer": "1427-1430 y"
    },
    {
        "question": "Ulugbek rasadxonasi  qaysi olim tomonidan  topilgan:",
        "a_answer": "Vyatkin",
        "t_answer": "A",
        "b_answer": "Shishkin",
        "c_answer": "Bartold",
        "d_answer": "Masson"
    },
    {
        "question": "Muzeyshunoslik strukturasini necha xil elementlar bor:",
        "a_answer": "4 xil",
        "t_answer": "A",
        "b_answer": "2 xil",
        "c_answer": "5 xil",
        "d_answer": "6 xil"
    },
    {
        "question": "Muzey ishining nazariyasining necha xil elementi bor:",
        "a_answer": "4 xil",
        "t_answer": "A",
        "b_answer": "6 xil",
        "c_answer": "3 xil",
        "d_answer": "2 xil"
    },
    {
        "question": "Muzey xarakterini bilishni nimalar o’rganadi:",
        "a_answer": "Hujjatlashtirish nazariyasi",
        "t_answer": "A",
        "b_answer": "Muzey ishi",
        "c_answer": "Muzey narsasi",
        "d_answer": "Ilmiy-fond ishlari nazariya"
    },
    {
        "question": "Amaliy muzeyshunoslikning necha xil bo’limi bor:",
        "a_answer": "3 xil",
        "t_answer": "A",
        "b_answer": "4 xil",
        "c_answer": "6 xil",
        "d_answer": "5 xil"
    },
    {
        "question": "Amaliy muzeyshunoslikni asosini nima tashkil qiladi:",
        "a_answer": "Ilmiy usul",
        "t_answer": "A",
        "b_answer": "Amaliy usul",
        "c_answer": "Maxsus usul",
        "d_answer": "Texnikaviy usul"
    },
    {
        "question": "Ilmiy usul izlanishlari necha xil",
        "a_answer": "2 xil",
        "t_answer": "A",
        "b_answer": "5 xil",
        "c_answer": "4 xil",
        "d_answer": "6 xil"
    },
    {
        "question": "Maxsus usul guruxi nimalarga bo’linadi:",
        "a_answer": "Umumiy va maxsus",
        "t_answer": "A",
        "b_answer": "Ilmiy va maxsus",
        "c_answer": "Ilmiy va texnikaviy",
        "d_answer": "Umumiy va ilmiy"
    },
    {
        "question": "Muzeyshunoslikning izlanishi elementlari nimalar bilan bog’liq:",
        "a_answer": "Tabiat va jamiyat rivojlanishi qonunlari",
        "t_answer": "A",
        "b_answer": "Psixologika",
        "c_answer": "Tabiat va gumanitar fanlar",
        "d_answer": "ijtimoiy siyosiy qarashlar"
    },
    {
        "question": "Muzeyshunoslikni asosiy elementlari nimalarga qaratiladi:",
        "a_answer": "Bilish protsessiyasiga",
        "t_answer": "A",
        "b_answer": "Ximiya va biologiyaga",
        "c_answer": "Tabiat va gumanitar fanlariga",
        "d_answer": "Ijtimoiy xayotga"
    },
    {
        "question": "Muzeyshunoslik qaysi fanlar sistemasiga kiradi:",
        "a_answer": "Ijtimoiy",
        "t_answer": "A",
        "b_answer": "Gumanitar",
        "c_answer": "Madaniy",
        "d_answer": "Ma’rifiy"
    },
    {
        "question": "Muzey faoliyati nima asosida rivojlanadi:",
        "a_answer": "Muzey fondlari",
        "t_answer": "A",
        "b_answer": "Ekspozitsiyalar",
        "c_answer": "Muzey ishi",
        "d_answer": "Muzey narsasi"
    },
    {
        "question": "Uqtirish, saqlash, bilim va xissiyotni berish qanaqa belgilardir:",
        "a_answer": "Dargohli",
        "t_answer": "A",
        "b_answer": "Muzey fondi",
        "c_answer": "Maxsus",
        "d_answer": "Ilmiy"
    },
    {
        "question": "Ramz qaysi belgilarga kiradi:",
        "a_answer": "Tasviriy",
        "t_answer": "A",
        "b_answer": "Texnikaviy",
        "c_answer": "Umumiy",
        "d_answer": "Maxsus"
    },
    {
        "question": "Fondning asosini nima tashkil etadi:",
        "a_answer": "Muzey narsalari, buyumlari",
        "t_answer": "A",
        "b_answer": "Ekspozitsiya, ko’rgazma",
        "c_answer": "Muzey faoliyati",
        "d_answer": "Muzeyshunoslik"
    },
    {
        "question": "Ilmiy yordamchi materiallar necha xil?",
        "a_answer": "4 xil",
        "t_answer": "A",
        "b_answer": "3 xil",
        "c_answer": "6 xil",
        "d_answer": "2 xil"
    },
    {
        "question": "Muzey fondlarining necha xil xarakterli xususiyati bor:",
        "a_answer": "Uch xil",
        "t_answer": "A",
        "b_answer": "Besh xil",
        "c_answer": "Olti xil",
        "d_answer": "Ikki xil"
    },
    {
        "question": "Muzey fondlari qanday tashkillashtiriladi:",
        "a_answer": "Muzey narsalari bilan.",
        "t_answer": "A",
        "b_answer": "Muzey amaliyoti bilan.",
        "c_answer": "Ilmiy va tarixiy to’lanish bilan.",
        "d_answer": "Ilmiy usul bilan."
    },
    {
        "question": "Fondlarni ilmiy tashkillashtirishda necha xil vazifa bajariladi:",
        "a_answer": "Ikki xil",
        "t_answer": "A",
        "b_answer": "Uch xil",
        "c_answer": "Olti xil",
        "d_answer": "To’rt xil"
    },
    {
        "question": "Muzey narsalarining fondi necha xilga bo’linadi:",
        "a_answer": "Ikki xil.",
        "t_answer": "A",
        "b_answer": "Uch xil.",
        "c_answer": "Olti xil.",
        "d_answer": "To’rt xil."
    },
    {
        "question": "Muzey ekspozitsiyalarini tayyorlashda  nimalar namoyon bo’ladi:",
        "a_answer": "Proektlashtirish, ekspozitsiya",
        "t_answer": "A",
        "b_answer": "Muzey fondlarida.",
        "c_answer": "Muzey narsalarida.",
        "d_answer": "Ilmiy usulda."
    }
]


class Command(BaseCommand):
    help = 'Import history questions into database'

    def handle(self, *args, **options):
        from backend.models import Questions  # <-- ilovangiz nomini o'zgartiring

        created = 0
        skipped = 0
        errors = 0

        for data in QUESTIONS_DATA:
            try:
                obj, was_created = Questions.objects.get_or_create(
                    question=data['question'],
                    defaults={
                        'a_answer': data['a_answer'],
                        'b_answer': data['b_answer'],
                        'c_answer': data['c_answer'],
                        'd_answer': data['d_answer'],
                        't_answer': data['t_answer'],
                    }
                )
                if was_created:
                    created += 1
                else:
                    skipped += 1
            except Exception as e:
                errors += 1
                self.stdout.write(self.style.ERROR(f"Xato: {e}"))

        self.stdout.write(self.style.SUCCESS(f'✅ Yaratildi: {created} ta savol'))
        self.stdout.write(self.style.WARNING(f'⏭️  Mavjud: {skipped} ta'))
        if errors:
            self.stdout.write(self.style.ERROR(f'❌ Xatolar: {errors} ta'))
        self.stdout.write(self.style.SUCCESS('📊 Jami DB da: 464 ta savol'))