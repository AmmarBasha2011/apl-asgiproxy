"""مولّد تلقائياً — مكتبة asgiproxy لـ APL.

مكتبة asgiproxy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asgiproxy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASGIPROXY_FUNCS = {
    "اسجيبروكسي_إعداد_أساس_URL_بروكسي_إعداد_ميكسين": "asgiproxy.config.BaseURLProxyConfigMixin",
    "اسجيبروكسي_إعداد_أساس_URL_بروكسي_إعداد_ميكسين_بروسيس_كلينت_هيديرس": "asgiproxy.config.BaseURLProxyConfigMixin.process_client_headers",
    "اسجيبروكسي_إعداد_أساس_URL_بروكسي_إعداد_ميكسين_جلب_وبستريم_ورل": "asgiproxy.config.BaseURLProxyConfigMixin.get_upstream_url",
    "اسجيبروكسي_إعداد_بروكسي_إعداد": "asgiproxy.config.ProxyConfig",
    "اسجيبروكسي_إعداد_بروكسي_إعداد_بروسيس_كلينت_هيديرس": "asgiproxy.config.ProxyConfig.process_client_headers",
    "اسجيبروكسي_إعداد_بروكسي_إعداد_بروسيس_وبستريم_هيديرس": "asgiproxy.config.ProxyConfig.process_upstream_headers",
    "اسجيبروكسي_إعداد_بروكسي_إعداد_جلب_كلينت_بروتوكولس": "asgiproxy.config.ProxyConfig.get_client_protocols",
    "اسجيبروكسي_إعداد_بروكسي_إعداد_جلب_وبستريم_هتب_خيارات": "asgiproxy.config.ProxyConfig.get_upstream_http_options",
    "اسجيبروكسي_إعداد_بروكسي_إعداد_جلب_وبستريم_ورل": "asgiproxy.config.ProxyConfig.get_upstream_url",
    "اسجيبروكسي_إعداد_بروكسي_إعداد_جلب_وبستريم_ورل_ويث_كويري": "asgiproxy.config.ProxyConfig.get_upstream_url_with_query",
    "اسجيبروكسي_إعداد_بروكسي_إعداد_جلب_وبستريم_ويبسوكيت_خيارات": "asgiproxy.config.ProxyConfig.get_upstream_websocket_options",
    "اسجيبروكسي_بروكسيس_هتب_بروكسي_هتب": "asgiproxy.proxies.http.proxy_http",
    "اسجيبروكسي_بروكسيس_هتب_جلب_بروكسي_ريسبونس": "asgiproxy.proxies.http.get_proxy_response",
    "اسجيبروكسي_بروكسيس_هتب_ديتيرمين_اوتجوينج_ستريمينج": "asgiproxy.proxies.http.determine_outgoing_streaming",
    "اسجيبروكسي_بروكسيس_هتب_ديتيرمين_ينكومينج_ستريمينج": "asgiproxy.proxies.http.determine_incoming_streaming",
    "اسجيبروكسي_بروكسيس_هتب_كونفيرت_بروكسي_ريسبونس_إلى_وسير_ريسبونس": "asgiproxy.proxies.http.convert_proxy_response_to_user_response",
    "اسجيبروكسي_بروكسيس_ويبسوكيت_بروكسي_ويبسوكيت": "asgiproxy.proxies.websocket.proxy_websocket",
    "اسجيبروكسي_بروكسيس_ويبسوكيت_ونكنون_ميساج": "asgiproxy.proxies.websocket.UnknownMessage",
    "اسجيبروكسي_بروكسيس_ويبسوكيت_ويب_سوكيت_بروكسي_كونتيكست": "asgiproxy.proxies.websocket.WebSocketProxyContext",
    "اسجيبروكسي_بروكسيس_ويبسوكيت_ويب_سوكيت_بروكسي_كونتيكست_سيند_كلينت_إلى_وبستريم": "asgiproxy.proxies.websocket.WebSocketProxyContext.send_client_to_upstream",
    "اسجيبروكسي_بروكسيس_ويبسوكيت_ويب_سوكيت_بروكسي_كونتيكست_سيند_وبستريم_إلى_كلينت": "asgiproxy.proxies.websocket.WebSocketProxyContext.send_upstream_to_client",
    "اسجيبروكسي_بروكسيس_ويبسوكيت_ويب_سوكيت_بروكسي_كونتيكست_كلينت_إلى_وبستريم_لوب": "asgiproxy.proxies.websocket.WebSocketProxyContext.client_to_upstream_loop",
    "اسجيبروكسي_بروكسيس_ويبسوكيت_ويب_سوكيت_بروكسي_كونتيكست_لوب": "asgiproxy.proxies.websocket.WebSocketProxyContext.loop",
    "اسجيبروكسي_بروكسيس_ويبسوكيت_ويب_سوكيت_بروكسي_كونتيكست_وبستريم_إلى_كلينت_لوب": "asgiproxy.proxies.websocket.WebSocketProxyContext.upstream_to_client_loop",
    "اسجيبروكسي_سيمبل_بروكسي_ماك_سيمبل_بروكسي_اب": "asgiproxy.simple_proxy.make_simple_proxy_app",
    "اسجيبروكسي_كونتيكست_بروكسي_كونتيكست": "asgiproxy.context.ProxyContext",
    "اسجيبروكسي_كونتيكست_بروكسي_كونتيكست_أغلق": "asgiproxy.context.ProxyContext.close",
    "اسجيبروكسي_وتيلس_ستريمس_اقرأ_تدفق_ين_تشونكس": "asgiproxy.utils.streams.read_stream_in_chunks",
}

ASGIPROXY_CONSTS = {
    "اسجيبروكسي_بروكسيس_هتب_اوتجوينج_ستريمينج_ثريشولد": "asgiproxy.proxies.http.OUTGOING_STREAMING_THRESHOLD",
    "اسجيبروكسي_بروكسيس_هتب_ينكومينج_ستريمينج_ثريشولد": "asgiproxy.proxies.http.INCOMING_STREAMING_THRESHOLD",
}

IMPORT_MODULES = ['asgiproxy', 'asgiproxy.config', 'asgiproxy.context', 'asgiproxy.proxies.http', 'asgiproxy.proxies.websocket', 'asgiproxy.simple_proxy', 'asgiproxy.utils.streams']
IMPORT_CHECK = r"(?<![\w.])(?:asgiproxy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASGIPROXY_HELP = [
    "# asgiproxy - مكتبة asgiproxy للغة APL",
]

_ASGIPROXY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asgiproxy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASGIPROXY_CONSTS:
        return ASGIPROXY_CONSTS[word]
    if word in ASGIPROXY_FUNCS:
        return ASGIPROXY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASGIPROXY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASGIPROXY_TOKEN.sub(_asgiproxy_replace, text)
