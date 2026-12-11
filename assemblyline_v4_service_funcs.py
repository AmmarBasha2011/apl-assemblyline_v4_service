"""مولّد تلقائياً — مكتبة assemblyline_v4_service لـ APL.

مكتبة assemblyline_v4_service للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية assemblyline_v4_service، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASSEMBLYLINE_V4_SERVICE_FUNCS = {
    "اسيمبليلين_ف_4_سيرفيك_كومون_وتيلس_الارم_كلوك": "assemblyline_v4_service.common.utils.alarm_clock",
    "اسيمبليلين_ف_4_سيرفيك_كومون_وتيلس_ضبط_ديث_سيجنال": "assemblyline_v4_service.common.utils.set_death_signal",
    "اسيمبليلين_ف_4_سيرفيك_كومون_وتيلس_مهلة_استثناء": "assemblyline_v4_service.common.utils.TimeoutException",
    "اسيمبليلين_ف_4_سيرفيك_كومون_وتيلس_يكستراكت_باسوردس": "assemblyline_v4_service.common.utils.extract_passwords",
    "اسيمبليلين_ف_4_سيرفيك_هيلثز_بيرفورم_تشيك": "assemblyline_v4_service.healthz.perform_check",
}

ASSEMBLYLINE_V4_SERVICE_CONSTS = {
    "اسيمبليلين_ف_4_سيرفيك_كومون_وتيلس_ديفيلوبمينت_MODE": "assemblyline_v4_service.common.utils.DEVELOPMENT_MODE",
    "اسيمبليلين_ف_4_سيرفيك_هيلثز_ريكويست_مهلة": "assemblyline_v4_service.healthz.REQUEST_TIMEOUT",
    "اسيمبليلين_ف_4_سيرفيك_هيلثز_سيرفيك_سيرفير_CA": "assemblyline_v4_service.healthz.SERVICE_SERVER_CA",
    "اسيمبليلين_ف_4_سيرفيك_هيلثز_وبداتيس_CA": "assemblyline_v4_service.healthz.UPDATES_CA",
}

IMPORT_MODULES = ['assemblyline_v4_service', 'assemblyline_v4_service.common.utils', 'assemblyline_v4_service.healthz']
IMPORT_CHECK = r"(?<![\w.])(?:assemblyline_v4_service)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASSEMBLYLINE_V4_SERVICE_HELP = [
    "# assemblyline_v4_service - مكتبة assemblyline_v4_service للغة APL",
]

_ASSEMBLYLINE_V4_SERVICE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _assemblyline_v4_service_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASSEMBLYLINE_V4_SERVICE_CONSTS:
        return ASSEMBLYLINE_V4_SERVICE_CONSTS[word]
    if word in ASSEMBLYLINE_V4_SERVICE_FUNCS:
        return ASSEMBLYLINE_V4_SERVICE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASSEMBLYLINE_V4_SERVICE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASSEMBLYLINE_V4_SERVICE_TOKEN.sub(_assemblyline_v4_service_replace, text)
