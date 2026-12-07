"""مولّد تلقائياً — مكتبة lanzakit_tester لـ APL.

مكتبة lanzakit_tester للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lanzakit_tester، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANZAKIT_TESTER_FUNCS = {
    "لانزاكيت_تيستير_سيرفير_اناليز_بيثون_ملف": "lanzakit_tester.server.analyze_python_file",
    "لانزاكيت_تيستير_سيرفير_جينيرات_اند_فاليدات_تيستس": "lanzakit_tester.server.generate_and_validate_tests",
    "لانزاكيت_تيستير_سيرفير_جينيرات_تيستس_فور_ملف": "lanzakit_tester.server.generate_tests_for_file",
    "لانزاكيت_تيستير_سيرفير_شغّل": "lanzakit_tester.server.run",
    "لانزاكيت_تيستير_كلي_مين": "lanzakit_tester.cli.main",
}

LANZAKIT_TESTER_CONSTS = {
    "لانزاكيت_تيستير_سيرفير_MODEL": "lanzakit_tester.server.MODEL",
    "لانزاكيت_تيستير_سيرفير_جينيرات_TESTS_برومبت": "lanzakit_tester.server.GENERATE_TESTS_PROMPT",
}

IMPORT_MODULES = ['lanzakit_tester', 'lanzakit_tester.cli', 'lanzakit_tester.server']
IMPORT_CHECK = r"(?<![\w.])(?:lanzakit_tester)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANZAKIT_TESTER_HELP = [
    "# lanzakit_tester - مكتبة lanzakit_tester للغة APL",
]

_LANZAKIT_TESTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lanzakit_tester_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANZAKIT_TESTER_CONSTS:
        return LANZAKIT_TESTER_CONSTS[word]
    if word in LANZAKIT_TESTER_FUNCS:
        return LANZAKIT_TESTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANZAKIT_TESTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANZAKIT_TESTER_TOKEN.sub(_lanzakit_tester_replace, text)
