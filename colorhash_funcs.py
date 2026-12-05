"""مولّد تلقائياً — مكتبة colorhash لـ APL.

مكتبة colorhash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية colorhash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COLORHASH_FUNCS = {
    "كولورهاش_جلب_كورينت_فيرسيون": "colorhash.get_current_version",
    "كولورهاش_كولورهاش_رجب_2_هيكس": "colorhash.colorhash.rgb2hex",
    "كولورهاش_كولورهاش_كرك_32_هاش": "colorhash.colorhash.crc32_hash",
    "كولورهاش_كولورهاش_كولور_هاش": "colorhash.colorhash.ColorHash",
    "كولورهاش_كولورهاش_كولور_هاش_2": "colorhash.colorhash.color_hash",
    "كولورهاش_كولورهاش_هسل_2_رجب": "colorhash.colorhash.hsl2rgb",
    "كولورهاش_كولورهاش_هوي_إلى_رجب": "colorhash.colorhash.hue_to_rgb",
}

COLORHASH_CONSTS = {
    "كولورهاش_كولورهاش_HUE_بوكيت_COUNT": "colorhash.colorhash.HUE_BUCKET_COUNT",
    "كولورهاش_كولورهاش_MAX_HUE": "colorhash.colorhash.MAX_HUE",
    "كولورهاش_كولورهاش_MAX_HUE_بوكيت_INDEX": "colorhash.colorhash.MAX_HUE_BUCKET_INDEX",
    "كولورهاش_كولورهاش_MIN_HUE": "colorhash.colorhash.MIN_HUE",
}

IMPORT_MODULES = ['colorhash', 'colorhash.colorhash']
IMPORT_CHECK = r"(?<![\w.])(?:colorhash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLORHASH_HELP = [
    "# colorhash - مكتبة colorhash للغة APL",
]

_COLORHASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _colorhash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COLORHASH_CONSTS:
        return COLORHASH_CONSTS[word]
    if word in COLORHASH_FUNCS:
        return COLORHASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COLORHASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COLORHASH_TOKEN.sub(_colorhash_replace, text)
