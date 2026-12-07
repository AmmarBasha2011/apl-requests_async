"""مولّد تلقائياً — مكتبة requests_async لـ APL.

مكتبة requests_async للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية requests_async، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REQUESTS_ASYNC_FUNCS = {
    "ريكويستس_اسينك_كلينت_احذف": "requests_async.client.delete",
    "ريكويستس_اسينك_كلينت_اسينك_سيسيون": "requests_async.client.AsyncSession",
    "ريكويستس_اسينك_كلينت_اسينك_سيسيون_احذف": "requests_async.client.AsyncSession.delete",
    "ريكويستس_اسينك_كلينت_اسينك_سيسيون_باتش": "requests_async.client.AsyncSession.patch",
    "ريكويستس_اسينك_كلينت_اسينك_سيسيون_بوت": "requests_async.client.AsyncSession.put",
    "ريكويستس_اسينك_كلينت_اسينك_سيسيون_بوست": "requests_async.client.AsyncSession.post",
    "ريكويستس_اسينك_كلينت_اسينك_سيسيون_جلب": "requests_async.client.AsyncSession.get",
    "ريكويستس_اسينك_كلينت_اسينك_سيسيون_خيارات": "requests_async.client.AsyncSession.options",
    "ريكويستس_اسينك_كلينت_اسينك_سيسيون_رأس": "requests_async.client.AsyncSession.head",
    "ريكويستس_اسينك_كلينت_اسينك_سيسيون_ريكويست": "requests_async.client.AsyncSession.request",
    "ريكويستس_اسينك_كلينت_باتش": "requests_async.client.patch",
    "ريكويستس_اسينك_كلينت_بوت": "requests_async.client.put",
    "ريكويستس_اسينك_كلينت_بوست": "requests_async.client.post",
    "ريكويستس_اسينك_كلينت_جلب": "requests_async.client.get",
    "ريكويستس_اسينك_كلينت_خيارات": "requests_async.client.options",
    "ريكويستس_اسينك_كلينت_رأس": "requests_async.client.head",
    "ريكويستس_اسينك_كلينت_ريكويست": "requests_async.client.request",
}

REQUESTS_ASYNC_CONSTS = {
}

IMPORT_MODULES = ['requests_async', 'requests_async.client']
IMPORT_CHECK = r"(?<![\w.])(?:requests_async)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REQUESTS_ASYNC_HELP = [
    "# requests_async - مكتبة requests_async للغة APL",
]

_REQUESTS_ASYNC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _requests_async_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REQUESTS_ASYNC_CONSTS:
        return REQUESTS_ASYNC_CONSTS[word]
    if word in REQUESTS_ASYNC_FUNCS:
        return REQUESTS_ASYNC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REQUESTS_ASYNC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REQUESTS_ASYNC_TOKEN.sub(_requests_async_replace, text)
