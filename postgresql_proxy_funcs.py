"""مولّد تلقائياً — مكتبة postgresql_proxy لـ APL.

مكتبة postgresql_proxy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية postgresql_proxy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POSTGRESQL_PROXY_FUNCS = {
    "بوستجريسقل_بروكسي_إعداد_ستشيما_إعداد": "postgresql_proxy.config_schema.Config",
    "بوستجريسقل_بروكسي_إعداد_ستشيما_ستشيما": "postgresql_proxy.config_schema.Schema",
    "بوستجريسقل_بروكسي_إعداد_ستشيما_سيتينجس": "postgresql_proxy.config_schema.Settings",
    "بوستجريسقل_بروكسي_إعداد_ستشيما_كونيكتيون": "postgresql_proxy.config_schema.Connection",
    "بوستجريسقل_بروكسي_إعداد_ستشيما_ينتيرسيبت_ريسبونس_سيتينجس": "postgresql_proxy.config_schema.InterceptResponseSettings",
    "بوستجريسقل_بروكسي_إعداد_ستشيما_ينتيرسيبت_سيتينجس": "postgresql_proxy.config_schema.InterceptSettings",
    "بوستجريسقل_بروكسي_إعداد_ستشيما_ينتيرسيبت_كوماند_سيتينجس": "postgresql_proxy.config_schema.InterceptCommandSettings",
    "بوستجريسقل_بروكسي_إعداد_ستشيما_ينتيرسيبت_كويري_سيتينجس": "postgresql_proxy.config_schema.InterceptQuerySettings",
    "بوستجريسقل_بروكسي_إعداد_ستشيما_ينستانك_سيتينجس": "postgresql_proxy.config_schema.InstanceSettings",
    "بوستجريسقل_بروكسي_كونيكتيون_كونيكتيون": "postgresql_proxy.connection.Connection",
    "بوستجريسقل_بروكسي_كونيكتيون_كونيكتيون_بارس_طول": "postgresql_proxy.connection.Connection.parse_length",
    "بوستجريسقل_بروكسي_كونيكتيون_كونيكتيون_بروسيس_ينباوند_باكيت": "postgresql_proxy.connection.Connection.process_inbound_packet",
    "بوستجريسقل_بروكسي_كونيكتيون_كونيكتيون_ريسيفيد": "postgresql_proxy.connection.Connection.received",
    "بوستجريسقل_بروكسي_كونيكتيون_كونيكتيون_سينت": "postgresql_proxy.connection.Connection.sent",
    "بوستجريسقل_بروكسي_كونيكتيون_كونيكتيون_ينكود_طول": "postgresql_proxy.connection.Connection.encode_length",
}

POSTGRESQL_PROXY_CONSTS = {
}

IMPORT_MODULES = ['postgresql_proxy', 'postgresql_proxy.config_schema', 'postgresql_proxy.connection']
IMPORT_CHECK = r"(?<![\w.])(?:postgresql_proxy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POSTGRESQL_PROXY_HELP = [
    "# postgresql_proxy - مكتبة postgresql_proxy للغة APL",
]

_POSTGRESQL_PROXY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _postgresql_proxy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POSTGRESQL_PROXY_CONSTS:
        return POSTGRESQL_PROXY_CONSTS[word]
    if word in POSTGRESQL_PROXY_FUNCS:
        return POSTGRESQL_PROXY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POSTGRESQL_PROXY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POSTGRESQL_PROXY_TOKEN.sub(_postgresql_proxy_replace, text)
