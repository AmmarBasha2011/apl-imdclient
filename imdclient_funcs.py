"""مولّد تلقائياً — مكتبة imdclient لـ APL.

مكتبة imdclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية imdclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMDCLIENT_FUNCS = {
    "يمدكلينت_IMD_بروتوكول_IMD_سيسيون_معلومات": "imdclient.IMDProtocol.IMDSessionInfo",
    "يمدكلينت_IMD_بروتوكول_IMD_هيدير": "imdclient.IMDProtocol.IMDHeader",
    "يمدكلينت_IMD_بروتوكول_IMD_هيدير_نوع": "imdclient.IMDProtocol.IMDHeaderType",
    "يمدكلينت_IMD_بروتوكول_IMD_وقت": "imdclient.IMDProtocol.IMDTime",
    "يمدكلينت_IMD_بروتوكول_إنشاء_هيدير_بايتات": "imdclient.IMDProtocol.create_header_bytes",
    "يمدكلينت_IMD_بروتوكول_إنشاء_ينيرجي_بايتات": "imdclient.IMDProtocol.create_energy_bytes",
    "يمدكلينت_IMD_بروتوكول_بارس_بوكس_بايتات": "imdclient.IMDProtocol.parse_box_bytes",
    "يمدكلينت_IMD_بروتوكول_بارس_هيدير_بايتات": "imdclient.IMDProtocol.parse_header_bytes",
    "يمدكلينت_IMD_بروتوكول_بارس_يمدف_3_سيسيون_معلومات": "imdclient.IMDProtocol.parse_imdv3_session_info",
    "يمدكلينت_IMD_بروتوكول_بارس_ينيرجي_بايتات": "imdclient.IMDProtocol.parse_energy_bytes",
    "يمدكلينت_وتيلس_ابروكسيمات_تيميستيب_ميمسيز": "imdclient.utils.approximate_timestep_memsize",
    "يمدكلينت_وتيلس_اقرأ_ينتو_بوف": "imdclient.utils.read_into_buf",
    "يمدكلينت_وتيلس_بارس_هوست_بورت": "imdclient.utils.parse_host_port",
    "يمدكلينت_وتيلس_تيميت": "imdclient.utils.timeit",
    "يمدكلينت_وتيلس_سوك_يحتوي_بيانات": "imdclient.utils.sock_contains_data",
}

IMDCLIENT_CONSTS = {
    "يمدكلينت_IMD_بروتوكول_يمداويتجوتيم": "imdclient.IMDProtocol.IMDAWAITGOTIME",
    "يمدكلينت_IMD_بروتوكول_يمدبوكسباكيتلينجث": "imdclient.IMDProtocol.IMDBOXPACKETLENGTH",
    "يمدكلينت_IMD_بروتوكول_يمدتيميباكيتلينجث": "imdclient.IMDProtocol.IMDTIMEPACKETLENGTH",
    "يمدكلينت_IMD_بروتوكول_يمدهيديرسيز": "imdclient.IMDProtocol.IMDHEADERSIZE",
    "يمدكلينت_IMD_بروتوكول_يمدينيرجيباكيتلينجث": "imdclient.IMDProtocol.IMDENERGYPACKETLENGTH",
}

IMPORT_MODULES = ['imdclient', 'imdclient.IMDClient', 'imdclient.IMDProtocol', 'imdclient.utils']
IMPORT_CHECK = r"(?<![\w.])(?:imdclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMDCLIENT_HELP = [
    "# imdclient - مكتبة imdclient للغة APL",
]

_IMDCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _imdclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMDCLIENT_CONSTS:
        return IMDCLIENT_CONSTS[word]
    if word in IMDCLIENT_FUNCS:
        return IMDCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMDCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMDCLIENT_TOKEN.sub(_imdclient_replace, text)
