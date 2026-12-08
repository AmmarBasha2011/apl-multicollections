"""مولّد تلقائياً — مكتبة multicollections لـ APL.

مكتبة multicollections للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية multicollections، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MULTICOLLECTIONS_FUNCS = {
    "مولتيكوليكتيونس_ابك_عناصر_عرض": "multicollections.abc.ItemsView",
    "مولتيكوليكتيونس_ابك_قيم_عرض": "multicollections.abc.ValuesView",
    "مولتيكوليكتيونس_ابك_مفاتيح_عرض": "multicollections.abc.KeysView",
    "مولتيكوليكتيونس_ابك_موتابل_مولتي_مابينج": "multicollections.abc.MutableMultiMapping",
    "مولتيكوليكتيونس_ابك_موتابل_مولتي_مابينج_أضف": "multicollections.abc.MutableMultiMapping.add",
    "مولتيكوليكتيونس_ابك_موتابل_مولتي_مابينج_اسحب": "multicollections.abc.MutableMultiMapping.pop",
    "مولتيكوليكتيونس_ابك_موتابل_مولتي_مابينج_اسحب_عنصراً": "multicollections.abc.MutableMultiMapping.popitem",
    "مولتيكوليكتيونس_ابك_موتابل_مولتي_مابينج_امسح": "multicollections.abc.MutableMultiMapping.clear",
    "مولتيكوليكتيونس_ابك_موتابل_مولتي_مابينج_بوبال": "multicollections.abc.MutableMultiMapping.popall",
    "مولتيكوليكتيونس_ابك_موتابل_مولتي_مابينج_بوبون": "multicollections.abc.MutableMultiMapping.popone",
    "مولتيكوليكتيونس_ابك_موتابل_مولتي_مابينج_حدّث": "multicollections.abc.MutableMultiMapping.update",
    "مولتيكوليكتيونس_ابك_موتابل_مولتي_مابينج_مدّد": "multicollections.abc.MutableMultiMapping.extend",
    "مولتيكوليكتيونس_ابك_موتابل_مولتي_مابينج_ميرج": "multicollections.abc.MutableMultiMapping.merge",
    "مولتيكوليكتيونس_ابك_مولتي_مابينج": "multicollections.abc.MultiMapping",
    "مولتيكوليكتيونس_ابك_مولتي_مابينج_جيتال": "multicollections.abc.MultiMapping.getall",
    "مولتيكوليكتيونس_ابك_مولتي_مابينج_جيتون": "multicollections.abc.MultiMapping.getone",
    "مولتيكوليكتيونس_ابك_مولتي_مابينج_عرض": "multicollections.abc.MultiMappingView",
    "مولتيكوليكتيونس_ابك_مولتي_مابينج_عناصر": "multicollections.abc.MultiMapping.items",
    "مولتيكوليكتيونس_ابك_مولتي_مابينج_قيم": "multicollections.abc.MultiMapping.values",
    "مولتيكوليكتيونس_ابك_مولتي_مابينج_مفاتيح": "multicollections.abc.MultiMapping.keys",
    "مولتيكوليكتيونس_ابك_ويث_افتراضي": "multicollections.abc.with_default",
    "مولتيكوليكتيونس_مولتي_قاموس": "multicollections.MultiDict",
    "مولتيكوليكتيونس_مولتي_قاموس_أضف": "multicollections.MultiDict.add",
    "مولتيكوليكتيونس_مولتي_قاموس_اسحب_عنصراً": "multicollections.MultiDict.popitem",
    "مولتيكوليكتيونس_مولتي_قاموس_امسح": "multicollections.MultiDict.clear",
    "مولتيكوليكتيونس_مولتي_قاموس_انسخ": "multicollections.MultiDict.copy",
    "مولتيكوليكتيونس_مولتي_قاموس_بوبال": "multicollections.MultiDict.popall",
    "مولتيكوليكتيونس_مولتي_قاموس_بوبون": "multicollections.MultiDict.popone",
    "مولتيكوليكتيونس_مولتي_قاموس_جلب": "multicollections.MultiDict.get",
    "مولتيكوليكتيونس_مولتي_قاموس_جيتال": "multicollections.MultiDict.getall",
    "مولتيكوليكتيونس_مولتي_قاموس_جيتون": "multicollections.MultiDict.getone",
    "مولتيكوليكتيونس_مولتي_قاموس_ضبط_افتراضي": "multicollections.MultiDict.setdefault",
}

MULTICOLLECTIONS_CONSTS = {
}

IMPORT_MODULES = ['multicollections', 'multicollections.abc']
IMPORT_CHECK = r"(?<![\w.])(?:multicollections)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MULTICOLLECTIONS_HELP = [
    "# multicollections - مكتبة multicollections للغة APL",
]

_MULTICOLLECTIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _multicollections_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MULTICOLLECTIONS_CONSTS:
        return MULTICOLLECTIONS_CONSTS[word]
    if word in MULTICOLLECTIONS_FUNCS:
        return MULTICOLLECTIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MULTICOLLECTIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MULTICOLLECTIONS_TOKEN.sub(_multicollections_replace, text)
