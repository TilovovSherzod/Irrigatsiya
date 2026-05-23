"""
╔══════════════════════════════════════════════════════════════╗
║  IRRIGATSIYA VA MELIORATSIYA — TELEGRAM QUIZ BOT  v2.0      ║
║  Python-telegram-bot v20+ (Async)                           ║
║                                                              ║
║  Yangilik: Barcha variant javoblari xabar ichida to'liq     ║
║  ko'rinadi. Tugmalarda faqat A / B / C / D harflari.        ║
╚══════════════════════════════════════════════════════════════╝

O'rnatish:
    pip install python-telegram-bot==20.7

Ishga tushirish:
    export BOT_TOKEN="<tokeningiz>"
    python irrigation_bot.py
"""

import os
import random
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# ──────────────────────────────────────────────
#  SOZLAMALAR
# ──────────────────────────────────────────────
BOT_TOKEN      = os.getenv("BOT_TOKEN", "8807678553:AAHDuYkhRZvd9r9-J0PEswSaFO5TNH57hgU")
SAVOLLAR_SONI  = 75
VARIANTLAR_SONI = 4   # A / B / C / D

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ──────────────────────────────────────────────
#  SAVOLLAR BAZASI (75 ta)
# ──────────────────────────────────────────────
SAVOLLAR_BAZASI = [
    {"id": 1,  "savol": '"Irrigatsiya" so\'zi nima ma\'noni anglatadi?',
     "javob": 'Lotincha "irrigatio" so\'zidan olingan, "sug\'orish" yoki "suv berish" degan ma\'noni anglatadi.'},
    {"id": 2,  "savol": '"Melioratsiya" so\'zi nima ma\'noni anglatadi?',
     "javob": 'Lotincha "melioratio" so\'zidan — "yaxshilash" degan ma\'noni anglatadi (erlar hosildorligini oshirish).'},
    {"id": 3,  "savol": "Suv hajmining o'lchov birligi:",
     "javob": "Kub metr (m³) yoki litr (l). Yirik miqyosda km³ ishlatiladi."},
    {"id": 4,  "savol": "Suv tezligining o'lchov birligi:",
     "javob": "Metr/sekund (m/s)."},
    {"id": 5,  "savol": "Suv sarfining o'lchov birligi:",
     "javob": "Kub metr/sekund (m³/s) yoki litr/sekund (l/s)."},
    {"id": 6,  "savol": "Sug'orish me'yorining o'lchov birligi:",
     "javob": "Kub metr/gektar (m³/ga)."},
    {"id": 7,  "savol": "Sug'orish gidromodulining o'lchov birligi:",
     "javob": "Litr/sekund/gektar (l/s/ga)."},
    {"id": 8,  "savol": "Gidrotexnik melioratsiyaning vazifasi:",
     "javob": "Muhandislik inshootlari orqali erning suv rejimini (sug'orish, quritish, sho'r yuvish) boshqarish."},
    {"id": 9,  "savol": "Kimyoviy melioratsiyaning vazifasi:",
     "javob": "Tuproqning kimyoviy tarkibini yaxshilash (gipslash, ohaklash) orqali unumdorlikni oshirish."},
    {"id": 10, "savol": "Madaniy-texnik melioratsiyaning vazifasi:",
     "javob": "Er yuzasini butalar, toshlar va kirtishlardan tozalash, tekislash."},
    {"id": 11, "savol": "O'rmon melioratsiyasining vazifasi:",
     "javob": "Ihotazorlar barpo etib tuproqni shamol va suv eroziyasidan himoya qilish."},
    {"id": 12, "savol": "Qishloq xo'jalik gidrotexnik melioratsiyasining vazifasi:",
     "javob": "Sug'oriladigan erlarda suv, havo va ozuqa rejimlarini o'simlik uchun maqbul holatga keltirish."},
    {"id": 13, "savol": "Agrotexnik melioratsiyaning vazifasi:",
     "javob": "Maxsus haydash va agrotexnik usullar orqali tuproq namligini saqlash va unumdorlikni oshirish."},
    {"id": 14, "savol": "Yer sharida sug'orish bilan shug'ullaniladigan mamlakatlar soni:",
     "javob": "90 dan ortiq davlatda sug'orma dehqonchilik mavjud."},
    {"id": 15, "savol": "Sug'orish maydoni bo'yicha yirik davlatlar tartibi:",
     "javob": "Hindiston, Xitoy, AQSH, Pokiston, Eron (O'zbekiston kuchli o'ntalikka kiradi)."},
    {"id": 16, "savol": "Hozirgi kunda O'zbekistondagi sug'oriladigan maydon ko'lami:",
     "javob": "Taxminan 4.3 million gektar."},
    {"id": 17, "savol": "Yer kurrasida sug'oriladigan maydon ko'lami:",
     "javob": "Taxminan 300-310 million gektar atrofida."},
    {"id": 18, "savol": "Melioratsiyaning vazifasi bo'yicha turlari:",
     "javob": "Sug'orish, quritish, eroziyaga qarshi, kimyoviy, termik va madaniy-texnik melioratsiya."},
    {"id": 19, "savol": "Qishloq xo'jaligi melioratsiyasini amalga oshirish bo'yicha turlari:",
     "javob": "Gidrotexnik, kimyoviy, agrotexnik, o'rmon-texnik."},
    {"id": 20, "savol": "Qishloq xo'jalik melioratsiyasining ob'ektlari:",
     "javob": "Tuproq qatlami, er osti suvlari, qishloq xo'jaligi ekinlari."},
    {"id": 21, "savol": "Qaysi holatda sug'orish ko'rinishi sanab o'tilgan?",
     "javob": "Egatlab sug'orish, marzalab sug'orish, bostirib sug'orish."},
    {"id": 22, "savol": "Sug'orishning asosiy turlari:",
     "javob": "Vegetatsiya (o'suv davri) va novegetatsiya (o'suv davridan tashqari) sug'orishlari."},
    {"id": 23, "savol": "Sug'orish ko'rinishlari:",
     "javob": "Yuzadan, yomg'irlatib, tomchilatib va tuproq ostidan sug'orish."},
    {"id": 24, "savol": "Novegetatsiya davridagi sug'orishning maqsadiga ko'ra turlari:",
     "javob": "Nam to'plash (yaxob), sho'r yuvish, ekishdan oldingi sug'orish."},
    {"id": 25, "savol": "Yerdan foydalanish koeffitsienti (Kyf):",
     "javob": "Ekin maydonining umumiy maydonga nisbati."},
    {"id": 26, "savol": "Yerni o'zlashtirish koeffitsienti:",
     "javob": "Foydalanilayotgan er maydonining o'zlashtirishga yaroqli umumiy maydonga nisbati."},
    {"id": 27, "savol": "Sug'orish suvi sifatini belgilovchi ko'rsatkichlar:",
     "javob": "Minerallashganlik darajasi (tuz miqdori), harorati va loyqaligi."},
    {"id": 28, "savol": "Faol qatlam nima?",
     "javob": "O'simlik ildiz tizimi joylashgan va namlik almashinuvi faol kechadigan tuproq qatlami (0.5-1.5 m)."},
    {"id": 29, "savol": "Sug'orish deganda nimani tushunasiz?",
     "javob": "Tuproqning suv rejimini sun'iy tartibga solib o'simlikning suvga bo'lgan ehtiyojini qondirish."},
    {"id": 30, "savol": "Faol qatlamning qiymatlari qancha bo'lishi mumkin?",
     "javob": "Ekin turiga qarab 0.4 m dan 1.2-1.5 m gacha."},
    {"id": 31, "savol": "Kapillyar nam sig'imi:",
     "javob": "Tuproq kapillyarlari orqali ko'tarilgan va ushlab turilgan maksimal suv miqdori."},
    {"id": 32, "savol": "Tuproqning chegaraviy dala nam sig'imi (ChDNS):",
     "javob": "Tuproq erkin suvlardan xalos bo'lgandan keyin o'zida ushlab qoladigan maksimal namlik."},
    {"id": 33, "savol": "Tuproqning to'la nam sig'imi (TNS):",
     "javob": "Tuproqdagi barcha g'ovaklarni suv to'liq egallagan holat (havo qolmaydi)."},
    {"id": 34, "savol": "Maksimal molekulyar nam sig'im (MMNS):",
     "javob": "Tuproq zarrachalari tomonidan molekulyar tortishish kuchi bilan ushlab turiladigan namlik miqdori."},
    {"id": 35, "savol": "Sug'orish tizimi deganda nimani tushunasiz?",
     "javob": "Suv manbai, gidrotexnik inshootlar, kanallar va sug'oriladigan erlarning o'zaro bog'langan majmuasi."},
    {"id": 36, "savol": "Sug'orish tizimidagi muvaqqat tarmoqlarning vazifasi:",
     "javob": "Suvni doimiy kanallardan sug'orish egatlari yoki maydonlariga bevosita etkazib berish."},
    {"id": 37, "savol": "Sug'orish tizimidagi doimiy tarmoqlarning vazifasi:",
     "javob": "Suvni manbadan sug'orish massivlariga muntazam va uzoq vaqt davomida etkazish."},
    {"id": 38, "savol": "Qishloq xo'jaligi ekinlarining yalpi suv iste'moli:",
     "javob": "Ekinning butun o'suv davri davomida transpiratsiya va bug'lanish (evapotranspiratsiya) uchun sarflanadigan suv."},
    {"id": 39, "savol": "Qishloq xo'jaligi ekinlari yalpi suv iste'molining boshqacha nomi:",
     "javob": "Suv iste'moli taqchilligi yoki evapotranspiratsiya."},
    {"id": 40, "savol": "Sug'orish normasi (me'yori) deb nimaga aytiladi?",
     "javob": "Bir marta sug'orishda 1 gektar maydonga beriladigan suv miqdori (m³/ga)."},
    {"id": 41, "savol": "Sug'orish rejimi nima?",
     "javob": "Sug'orish muddatlari, soni va me'yorlarining yig'indisi."},
    {"id": 42, "savol": "Mavsumiy sug'orish meyori nima?",
     "javob": "O'simlikning butun o'suv davri davomida beriladigan barcha sug'orish me'yorlari yig'indisi."},
    {"id": 43, "savol": "Suv berish gidromoduli nima?",
     "javob": "Bir gektar maydonni sug'orish uchun zarur bo'lgan suv sarfi (l/s/ga)."},
    {"id": 44, "savol": "Sug'orish gidromoduli nima?",
     "javob": "Sug'orish tizimidagi suv sarfini vaqt bo'yicha taqsimlanish grafigi."},
    {"id": 45, "savol": "Salmoqlashtirilgan (o'rtachalashtirilgan) gidromodul nima?",
     "javob": "Turli ekinlar ekilgan maydon uchun hisoblangan o'rtacha gidromodul qiymati."},
    {"id": 46, "savol": "Keltirilgan gidromodul nima?",
     "javob": "Sug'orish tarmog'idagi isroflarni hisobga olgan holda aniqlangan gidromodul."},
    {"id": 47, "savol": "Gidromodulning turlari:",
     "javob": "Xususiy, o'rtacha va maksimal (ordinata) gidromodullar."},
    {"id": 48, "savol": "Sug'orish texnikasi deganda nima tushuniladi?",
     "javob": "Suvni sug'orish tarmog'idan olib ekin maydoniga tarqatishda ishlatiladigan vositalar (egatlar, mashinalar)."},
    {"id": 49, "savol": "Sug'orish usuli deb nimaga aytiladi?",
     "javob": "Suvni tuproqqa etkazish va namlashning texnik yo'li (ustidan, ichidan, havoda)."},
    {"id": 50, "savol": "Yer ustidan sug'orish usuli nima?",
     "javob": "Suvning tuproq yuzasi bo'ylab egatlar yoki pollar orqali o'z oqimi bilan tarqalishi."},
    {"id": 51, "savol": "Qaysi holatda sug'orish usullari to'g'ri sanab o'tilgan?",
     "javob": "Yuzadan, yomg'irlatib, tomchilatib, tuproq ichidan sug'orish usullari."},
    {"id": 52, "savol": "Subirrigatsiya sug'orish usulining mohiyati:",
     "javob": "Tuproq ostidan, ya'ni suvni ildiz qatlamiga quvurlar orqali pastdan berish."},
    {"id": 53, "savol": "Tuproq ichidan sug'orish usuli:",
     "javob": "Suvni maxsus g'ovakli yoki tirqishli quvurlar (namlagichlar) orqali bevosita ildiz tizimiga etkazish."},
    {"id": 54, "savol": "Tomchilatib sug'orish usuli nima?",
     "javob": "Suvni o'simlik ildiziga maxsus tomizgichlar orqali kichik miqdorda va uzluksiz berish usuli."},
    {"id": 55, "savol": "Purkab sug'orish usuli nima?",
     "javob": "Suvni havoda mayda zarrachalarga parchalab, yomg'ir ko'rinishida o'simlik va er yuzasiga berish."},
    {"id": 56, "savol": "Yomg'irlatib sug'orish usuli nima?",
     "javob": "Maxsus agregat va yomg'irlatkich tizimlar orqali suvni bosim bilan havoga purkash."},
    {"id": 57, "savol": "Yomg'irlatib sug'orish usulini qo'llashning asosiy sharti:",
     "javob": "Tuproqning suv shimilish tezligi yomg'ir purkash jadalligidan yuqori bo'lishi (ko'llab qolmasligi uchun)."},
    {"id": 58, "savol": "Yomg'irlatib sug'orish jadalligi nima?",
     "javob": "Vaqt birligi ichida er yuzasiga tushgan yomg'ir qatlami qalinligi yoki suv hajmi (mm/min)."},
    {"id": 59, "savol": "Subirrigatsiya qanday ekinlar uchun tavsiya etiladi?",
     "javob": "Qimmatbaho sabzavotlar, mevali daraxtlar va issiqxona ekinlari uchun."},
    {"id": 60, "savol": "Subirrigatsiya qanday sharoitlarda qo'llaniladi?",
     "javob": "Er osti suvlari chuqur, tuproqning kapillyar ko'tarish xususiyati yuqori va relyef tekis bo'lganda."},
    {"id": 61, "savol": "Nov kanallarni qo'llash qaysi sharoitda tavsiya etiladi?",
     "javob": "Tuproqning tabiiy filtratsiyasi o'ta yuqori bo'lgan va relyef murakkab bo'lgan zonalarda."},
    {"id": 62, "savol": "Minimal brutto suv sarfi nima uchun xizmat qiladi?",
     "javob": "Ekinlarning eng kam suv talab qiladigan davrida kafolatlangan minimal ehtiyojni ta'minlash uchun."},
    {"id": 63, "savol": "Normal brutto suv sarfi nima uchun xizmat qiladi?",
     "javob": "Kanal gidravlik o'lchamlarini hisoblash va normal ekspluatatsiyani rejalashtirish uchun."},
    {"id": 64, "savol": "Tezlashtirilgan suv sarfi nima uchun xizmat qiladi?",
     "javob": "Vegetatsiyaning eng tig'iz davrida tizimga maksimal bosim bilan qisqa muddatda suv etkazish uchun."},
    {"id": 65, "savol": "Suv isrofining mutlaq qiymati formulasi:",
     "javob": "Sarf farqi orqali: ΔQ = Qbrutto − Qnetto (l/s yoki m³/s)."},
    {"id": 66, "savol": "Suv isrofining nisbiy qiymati formulasi:",
     "javob": "Foiz hisobida: ΔQ% = ((Qbrutto − Qnetto) / Qbrutto) × 100%."},
    {"id": 67, "savol": "Ko'p qismli sug'orish tarmog'ining umumiy FIK formulasi:",
     "javob": "Zanjirli ko'paytma: FIK_tizim = FIK₁ × FIK₂ × … × FIKₙ."},
    {"id": 68, "savol": "Sug'orish tizimining foydali ish koeffitsienti (FIK) formulasi:",
     "javob": "Dalaga etib borgan suvning manbadan olingan suvga nisbati: η = Qnetto / Qbrutto."},
    {"id": 69, "savol": "Sug'orish tarmog'i qismining FIK formulasi:",
     "javob": "Tarmoq chiqishidagi sarfning kirish sarfiga nisbati: η_qism = Qchiqish / Qkirish."},
    {"id": 70, "savol": "Beton qoplamali va quvurli tarmoqlar brutto sarfini aniqlash usuli:",
     "javob": "Filtratsiya isrofini minimal deb hisoblovchi maxsus empirik formulalar orqali."},
    {"id": 71, "savol": "Suv isrofiga qarshi kimyoviy chora-tadbirlar:",
     "javob": "Kanal o'zaniga gidroizolyatsion polimer plyonkalar yoki germetizator kimyoviy moddalar bilan ishlash."},
    {"id": 72, "savol": "Suv isrofiga qarshi qurilish chora-tadbirlari:",
     "javob": "Kanallarni beton qoplamalarga olish (lining), nov tizimlari yoki yopiq quvurli tarmoqlar qurish."},
    {"id": 73, "savol": "Suv isrofiga qarshi mexanik chora-tadbirlar:",
     "javob": "Kanal tubi va bag'irlarini mexanik zichlash hamda loyqa cho'ktirish (kolmataj) ishlari."},
    {"id": 74, "savol": "Suv isrofiga qarshi ekspluatatsion chora-tadbirlar:",
     "javob": "Suvdan foydalanish rejalarini nazorat qilish, kanallarni tozalash, gidropostlarni modernizatsiya qilish."},
    {"id": 75, "savol": "Suv isrofgarchiligini aniqlash usullari:",
     "javob": "Gidrometrik usul (suv o'lchash asboblari), hajmiy usul va suv balansi usullari."},
]

# ──────────────────────────────────────────────
#  FOYDALANUVCHI HOLATLARI
# ──────────────────────────────────────────────

def yangi_test_holati(user_id: int, users: dict) -> None:
    savollar = random.sample(SAVOLLAR_BAZASI, min(SAVOLLAR_SONI, len(SAVOLLAR_BAZASI)))
    users[user_id] = {
        "savollar"  : savollar,
        "joriy_idx" : 0,
        "togri"     : 0,
        "xato"      : 0,
        # joriy savol variantlarini saqlash (qayta chalkash bo'lmasligi uchun)
        "variantlar": [],
        "togri_var_idx": 0,
    }
    _yangi_variantlar_tayyorla(users[user_id])


def _yangi_variantlar_tayyorla(holat: dict) -> None:
    """Joriy savol uchun variantlar ro'yxati va to'g'ri indeksni tayyorlash."""
    idx    = holat["joriy_idx"]
    joriy  = holat["savollar"][idx]
    barcha = [s["javob"] for s in SAVOLLAR_BAZASI]

    xatolar   = random.sample([j for j in barcha if j != joriy["javob"]], VARIANTLAR_SONI - 1)
    variantlar = xatolar + [joriy["javob"]]
    random.shuffle(variantlar)

    holat["variantlar"]    = variantlar
    holat["togri_var_idx"] = variantlar.index(joriy["javob"])


def progress_bar(idx: int, jami: int, uzunlik: int = 14) -> str:
    tolgan = round(uzunlik * idx / jami)
    return "█" * tolgan + "░" * (uzunlik - tolgan)


# ──────────────────────────────────────────────
#  XABAR MATNI YARATISH
# ──────────────────────────────────────────────

HARFLAR   = ["A", "B", "C", "D"]
HAR_EMOJI = ["🇦", "🇧", "🇨", "🇩"]   # tugma uchun ko'rinarli emoji harflar


def savol_xabari_matn(holat: dict) -> str:
    """
    Savol va BARCHA VARIANTLAR xabar matni ichida to'liq ko'rsatiladi.
    Hech qanday matn tugmaga kirmaydi.
    """
    idx      = holat["joriy_idx"]
    jami     = len(holat["savollar"])
    joriy    = holat["savollar"][idx]
    pbar     = progress_bar(idx, jami)
    foiz     = int(idx / jami * 100)

    # Variant qatorlari
    variant_qatorlar = ""
    for i, var in enumerate(holat["variantlar"]):
        variant_qatorlar += f"\n{HARFLAR[i]})  {var}\n"

    matn = (
        f"📚 *Irrigatsiya va Melioratsiya — Test*\n"
        f"`{pbar}` {foiz}%\n"
        f"📌 Savol *{idx + 1}* / {jami}    ✅ {holat['togri']}   ❌ {holat['xato']}\n"
        f"{'─' * 32}\n\n"
        f"❓ *{joriy['savol']}*\n\n"
        f"{variant_qatorlar}\n"
        f"{'─' * 32}\n"
        f"_Quyidagi tugmalardan birini bosing:_"
    )
    return matn


def savol_klaviaturasi(togri_var_idx: int) -> InlineKeyboardMarkup:
    """
    Tugmalarda FAQAT harf — hech qanday uzun matn yo'q.
    callback_data: "j|<togri_idx>|<tanlangan_idx>"  (64 baytdan kichik)
    """
    tugmalar = [[
        InlineKeyboardButton(f"  {HAR_EMOJI[i]}  {HARFLAR[i]}  ", callback_data=f"j|{togri_var_idx}|{i}")
        for i in range(VARIANTLAR_SONI)
    ]]
    return InlineKeyboardMarkup(tugmalar)


def natija_xabari(holat: dict) -> str:
    jami  = holat["togri"] + holat["xato"]
    togri = holat["togri"]
    foiz  = togri / jami * 100 if jami else 0
    pbar  = progress_bar(togri, jami, uzunlik=20)

    if foiz >= 85:
        status, emoji = "A'LO — Mukammal natija!", "🏆"
    elif foiz >= 70:
        status, emoji = "YAXSHI — Zo'r ko'rsatkich!", "👍"
    elif foiz >= 55:
        status, emoji = "QONIQARLI — Takrorlash kerak", "📖"
    else:
        status, emoji = "QAYTA O'QISH TAVSIYA ETILADI", "📕"

    return (
        f"{emoji} *TEST YAKUNLANDI!*\n\n"
        f"```\n"
        f"Jami savollar    : {jami}\n"
        f"To'g'ri javoblar : {togri}\n"
        f"Xato javoblar    : {holat['xato']}\n"
        f"Samaradorlik     : {foiz:.1f}%\n"
        f"```\n"
        f"`{pbar}`\n\n"
        f"*{status}*\n\n"
        f"Qayta boshlash uchun /start bosing 🔁"
    )


# ──────────────────────────────────────────────
#  HANDLERS
# ──────────────────────────────────────────────

async def start_handler(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    uid   = update.effective_user.id
    users = ctx.bot_data.setdefault("users", {})
    yangi_test_holati(uid, users)

    await update.message.reply_text(
        "🌿 *Irrigatsiya va Melioratsiya* fanidan test!\n\n"
        "📋 Har savolda 4 ta variant xabar ichida to'liq ko'rsatiladi.\n"
        "👇 Pastdagi *A · B · C · D* tugmalardan to'g'risini bosing!\n\n"
        "/stop — testni to'xtatish\n"
        "/natija — joriy natijani ko'rish\n"
        "/help — yordam\n\n"
        "Muvaffaqiyat! 💧",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("▶️   Testni Boshlash", callback_data="boshlash")]
        ]),
    )


async def boshlash_cb(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    uid   = update.effective_user.id
    users = ctx.bot_data.setdefault("users", {})

    if uid not in users:
        yangi_test_holati(uid, users)

    holat = users[uid]
    await query.edit_message_text(
        savol_xabari_matn(holat),
        parse_mode="Markdown",
        reply_markup=savol_klaviaturasi(holat["togri_var_idx"]),
    )


async def javob_cb(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    uid   = update.effective_user.id
    users = ctx.bot_data.setdefault("users", {})

    if uid not in users:
        await query.edit_message_text(
            "⚠️ Test sessiyasi topilmadi. /start bosing.",
            parse_mode="Markdown",
        )
        return

    holat = users[uid]

    # callback_data: "j|togri_idx|tanlangan_idx"
    _, togri_s, tanlangan_s = query.data.split("|")
    togri_idx     = int(togri_s)
    tanlangan_idx = int(tanlangan_s)

    # Javob natijasi
    joriy     = holat["savollar"][holat["joriy_idx"]]
    togri_var = holat["variantlar"][togri_idx]

    if tanlangan_idx == togri_idx:
        holat["togri"] += 1
        natija_qism = (
            f"✅ *TO'G'RI!* Barakalla! 🎉\n\n"
            f"📝 Javob: _{togri_var}_"
        )
    else:
        holat["xato"] += 1
        tanlangan_var = holat["variantlar"][tanlangan_idx]
        natija_qism = (
            f"❌ *XATO!*\n\n"
            f"Siz tanladingiz: _{tanlangan_var}_\n\n"
            f"✔️ *To'g'ri javob:*\n_{togri_var}_"
        )

    holat["joriy_idx"] += 1

    # Test tugadi?
    if holat["joriy_idx"] >= len(holat["savollar"]):
        yakuniy = natija_qism + "\n\n" + natija_xabari(holat)
        del users[uid]
        await query.edit_message_text(
            yakuniy,
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔁   Qayta Boshlash", callback_data="boshlash")]
            ]),
        )
    else:
        # Yangi savol uchun variantlar tayyorla
        _yangi_variantlar_tayyorla(holat)
        keyingi_matn = savol_xabari_matn(holat)
        birga = natija_qism + f"\n\n{'─' * 32}\n\n" + keyingi_matn
        await query.edit_message_text(
            birga,
            parse_mode="Markdown",
            reply_markup=savol_klaviaturasi(holat["togri_var_idx"]),
        )


async def natija_handler(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    uid   = update.effective_user.id
    users = ctx.bot_data.get("users", {})

    if uid not in users:
        await update.message.reply_text(
            "📭 Faol test sessiyangiz yo'q.\n/start bosib test boshlang!",
            parse_mode="Markdown",
        )
        return

    holat = users[uid]
    jami  = holat["togri"] + holat["xato"]
    if jami == 0:
        await update.message.reply_text(
            "ℹ️ Hali hech bir savolga javob bermagansiz.",
            parse_mode="Markdown",
        )
        return

    await update.message.reply_text(
        natija_xabari(holat),
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("⬅️  Testni Davom Ettirish", callback_data="davom")],
            [InlineKeyboardButton("🔁  Yangi Test",            callback_data="yangi")],
        ]),
    )


async def davom_cb(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    uid   = update.effective_user.id
    users = ctx.bot_data.setdefault("users", {})

    if uid not in users:
        yangi_test_holati(uid, users)
    else:
        _yangi_variantlar_tayyorla(users[uid])   # variantlar qayta shuffle bo'lmasin

    holat = users[uid]
    await query.edit_message_text(
        savol_xabari_matn(holat),
        parse_mode="Markdown",
        reply_markup=savol_klaviaturasi(holat["togri_var_idx"]),
    )


async def yangi_cb(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    uid   = update.effective_user.id
    users = ctx.bot_data.setdefault("users", {})
    yangi_test_holati(uid, users)

    holat = users[uid]
    await query.edit_message_text(
        savol_xabari_matn(holat),
        parse_mode="Markdown",
        reply_markup=savol_klaviaturasi(holat["togri_var_idx"]),
    )


async def stop_handler(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    uid   = update.effective_user.id
    users = ctx.bot_data.get("users", {})
    if uid in users:
        del users[uid]
    await update.message.reply_text(
        "🛑 Test to'xtatildi.\nQayta boshlash uchun /start bosing.",
        parse_mode="Markdown",
    )


async def help_handler(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "📘 *BOT BUYRUQLARI*\n\n"
        "/start  — Yangi test boshlash\n"
        "/natija — Joriy natijani ko'rish\n"
        "/stop   — Testni to'xtatish\n"
        "/help   — Yordam\n\n"
        "💡 *Qoidalar:*\n"
        "• Har savolda 4 ta variant *xabar ichida* to'liq ko'rsatiladi.\n"
        "• Javob variantlari uzun bo'lsa ham hammasi o'qiladi.\n"
        "• Pastdagi 🇦 A · 🇧 B · 🇨 C · 🇩 D tugmalardan birini bosing.\n"
        f"• Testda jami {SAVOLLAR_SONI} ta savol bor.\n\n"
        "🏆 85%+  → A'LO\n"
        "👍 70%+  → Yaxshi\n"
        "📖 55%+  → Qoniqarli\n"
        "📕 55%-  → Qayta o'qish",
        parse_mode="Markdown",
    )


# ──────────────────────────────────────────────
#  MAIN
# ──────────────────────────────────────────────

def main() -> None:
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        print("‼️  BOT_TOKEN o'rnatilmagan!")
        print("   Terminalda:  export BOT_TOKEN='<tokeningiz>'")
        print("   yoki fayldagi BOT_TOKEN qatorini to'ldiring.")
        return

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start",  start_handler))
    app.add_handler(CommandHandler("stop",   stop_handler))
    app.add_handler(CommandHandler("natija", natija_handler))
    app.add_handler(CommandHandler("help",   help_handler))

    app.add_handler(CallbackQueryHandler(boshlash_cb, pattern="^boshlash$"))
    app.add_handler(CallbackQueryHandler(davom_cb,    pattern="^davom$"))
    app.add_handler(CallbackQueryHandler(yangi_cb,    pattern="^yangi$"))
    app.add_handler(CallbackQueryHandler(javob_cb,    pattern=r"^j\|"))

    logger.info("✅ Bot ishga tushdi! To'xtatish: Ctrl+C")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()