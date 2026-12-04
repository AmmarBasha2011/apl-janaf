"""مولّد تلقائياً — مكتبة janaf لـ APL.

مكتبة janaf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية janaf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JANAF_FUNCS = {
    "جاناف_تابل_تابل": "janaf.table.Table",
    "جاناف_تابل_تابل_إلى_كساري": "janaf.table.Table.to_xarray",
    "جاناف_تابل_تابل_اسم": "janaf.table.Table.name",
    "جاناف_تابل_تابل_بودي": "janaf.table.Table.body",
    "جاناف_تابل_تابل_دف": "janaf.table.Table.df",
    "جاناف_تابل_تابل_راو": "janaf.table.Table.raw",
    "جاناف_تابل_تابل_فنام": "janaf.table.Table.fname",
    "جاناف_تابل_تابل_فورمولا": "janaf.table.Table.formula",
    "جاناف_تابل_تابل_هيدير": "janaf.table.Table.header",
    "جاناف_فهرس_سيرتش": "janaf.index.search",
    "جاناف_فهرس_نوت_فريد": "janaf.index.NotUnique",
}

JANAF_CONSTS = {
    "جاناف_TYPE_تشيكينج": "janaf.TYPE_CHECKING",
    "جاناف_تابل_TYPE_تشيكينج": "janaf.table.TYPE_CHECKING",
}

IMPORT_MODULES = ['janaf', 'janaf.index', 'janaf.table']
IMPORT_CHECK = r"(?<![\w.])(?:janaf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JANAF_HELP = [
    "# janaf - مكتبة janaf للغة APL",
]

_JANAF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _janaf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JANAF_CONSTS:
        return JANAF_CONSTS[word]
    if word in JANAF_FUNCS:
        return JANAF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JANAF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JANAF_TOKEN.sub(_janaf_replace, text)
