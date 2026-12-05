"""مولّد تلقائياً — مكتبة siphash24 لـ APL.

مكتبة siphash24 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية siphash24، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIPHASH24_FUNCS = {
    "سيفاش_24_سيفاش_13": "siphash24.siphash13",
    "سيفاش_24_سيفاش_13_انسخ": "siphash24.siphash13.copy",
    "سيفاش_24_سيفاش_13_حدّث": "siphash24.siphash13.update",
    "سيفاش_24_سيفاش_13_ديجيست": "siphash24.siphash13.digest",
    "سيفاش_24_سيفاش_13_هيكسديجيست": "siphash24.siphash13.hexdigest",
    "سيفاش_24_سيفاش_13_ينتديجيست": "siphash24.siphash13.intdigest",
    "سيفاش_24_سيفاش_24": "siphash24.siphash24",
    "سيفاش_24_سيفاش_24_انسخ": "siphash24.siphash24.copy",
    "سيفاش_24_سيفاش_24_حدّث": "siphash24.siphash24.update",
    "سيفاش_24_سيفاش_24_ديجيست": "siphash24.siphash24.digest",
    "سيفاش_24_سيفاش_24_هيكسديجيست": "siphash24.siphash24.hexdigest",
    "سيفاش_24_سيفاش_24_ينتديجيست": "siphash24.siphash24.intdigest",
}

SIPHASH24_CONSTS = {
}

IMPORT_MODULES = ['siphash24']
IMPORT_CHECK = r"(?<![\w.])(?:siphash24)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIPHASH24_HELP = [
    "# siphash24 - مكتبة siphash24 للغة APL",
]

_SIPHASH24_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _siphash24_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIPHASH24_CONSTS:
        return SIPHASH24_CONSTS[word]
    if word in SIPHASH24_FUNCS:
        return SIPHASH24_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIPHASH24_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIPHASH24_TOKEN.sub(_siphash24_replace, text)
