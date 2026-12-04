"""مولّد تلقائياً — مكتبة flask_compress لـ APL.

مكتبة flask_compress للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_compress، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_COMPRESS_FUNCS = {
    "فلاسك_كومبريس_فلاسك_كومبريس_ذاكرة_مؤقتة_باكيند": "flask_compress.flask_compress.CacheBackend",
    "فلاسك_كومبريس_فلاسك_كومبريس_ذاكرة_مؤقتة_باكيند_جلب": "flask_compress.flask_compress.CacheBackend.get",
    "فلاسك_كومبريس_فلاسك_كومبريس_ذاكرة_مؤقتة_باكيند_ضبط": "flask_compress.flask_compress.CacheBackend.set",
    "فلاسك_كومبريس_فلاسك_كومبريس_قاموس_ذاكرة_مؤقتة": "flask_compress.flask_compress.DictCache",
    "فلاسك_كومبريس_فلاسك_كومبريس_قاموس_ذاكرة_مؤقتة_جلب": "flask_compress.flask_compress.DictCache.get",
    "فلاسك_كومبريس_فلاسك_كومبريس_قاموس_ذاكرة_مؤقتة_ضبط": "flask_compress.flask_compress.DictCache.set",
    "فلاسك_كومبريس_فلاسك_كومبريس_كومبريس": "flask_compress.flask_compress.Compress",
    "فلاسك_كومبريس_فلاسك_كومبريس_كومبريس_بعد_ريكويست": "flask_compress.flask_compress.Compress.after_request",
    "فلاسك_كومبريس_فلاسك_كومبريس_كومبريس_كومبريسيد": "flask_compress.flask_compress.Compress.compressed",
    "فلاسك_كومبريس_فلاسك_كومبريس_كومبريس_ينيت_اب": "flask_compress.flask_compress.Compress.init_app",
}

FLASK_COMPRESS_CONSTS = {
}

IMPORT_MODULES = ['flask_compress', 'flask_compress.flask_compress']
IMPORT_CHECK = r"(?<![\w.])(?:flask_compress)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_COMPRESS_HELP = [
    "# flask_compress - مكتبة flask_compress للغة APL",
]

_FLASK_COMPRESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_compress_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_COMPRESS_CONSTS:
        return FLASK_COMPRESS_CONSTS[word]
    if word in FLASK_COMPRESS_FUNCS:
        return FLASK_COMPRESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_COMPRESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_COMPRESS_TOKEN.sub(_flask_compress_replace, text)
