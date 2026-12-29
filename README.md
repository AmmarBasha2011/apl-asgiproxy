Last updated: 2026-12-07

# مكتبة asgiproxy للغة APL

مكتبة asgiproxy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `asgiproxy`.

## التثبيت

```
عمار مكتبة تحميل asgiproxy
```

أو من داخل مشروعك:

```apl
استورد asgiproxy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `asgiproxy`، فلازم تكون متسطبة:

```
pip install asgiproxy
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 28، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسجيبروكسي_إعداد_أساس_URL_بروكسي_إعداد_ميكسين` | `asgiproxy.config.BaseURLProxyConfigMixin` | دالة |
| `اسجيبروكسي_إعداد_أساس_URL_بروكسي_إعداد_ميكسين_بروسيس_كلينت_هيديرس` | `asgiproxy.config.BaseURLProxyConfigMixin.process_client_headers` | دالة |
| `اسجيبروكسي_إعداد_أساس_URL_بروكسي_إعداد_ميكسين_جلب_وبستريم_ورل` | `asgiproxy.config.BaseURLProxyConfigMixin.get_upstream_url` | دالة |
| `اسجيبروكسي_إعداد_بروكسي_إعداد` | `asgiproxy.config.ProxyConfig` | دالة |
| `اسجيبروكسي_إعداد_بروكسي_إعداد_بروسيس_كلينت_هيديرس` | `asgiproxy.config.ProxyConfig.process_client_headers` | دالة |
| `اسجيبروكسي_إعداد_بروكسي_إعداد_بروسيس_وبستريم_هيديرس` | `asgiproxy.config.ProxyConfig.process_upstream_headers` | دالة |
| `اسجيبروكسي_إعداد_بروكسي_إعداد_جلب_كلينت_بروتوكولس` | `asgiproxy.config.ProxyConfig.get_client_protocols` | دالة |
| `اسجيبروكسي_إعداد_بروكسي_إعداد_جلب_وبستريم_هتب_خيارات` | `asgiproxy.config.ProxyConfig.get_upstream_http_options` | دالة |
| `اسجيبروكسي_إعداد_بروكسي_إعداد_جلب_وبستريم_ورل` | `asgiproxy.config.ProxyConfig.get_upstream_url` | دالة |
| `اسجيبروكسي_إعداد_بروكسي_إعداد_جلب_وبستريم_ورل_ويث_كويري` | `asgiproxy.config.ProxyConfig.get_upstream_url_with_query` | دالة |
| `اسجيبروكسي_إعداد_بروكسي_إعداد_جلب_وبستريم_ويبسوكيت_خيارات` | `asgiproxy.config.ProxyConfig.get_upstream_websocket_options` | دالة |
| `اسجيبروكسي_بروكسيس_هتب_بروكسي_هتب` | `asgiproxy.proxies.http.proxy_http` | دالة |
| `اسجيبروكسي_بروكسيس_هتب_جلب_بروكسي_ريسبونس` | `asgiproxy.proxies.http.get_proxy_response` | دالة |
| `اسجيبروكسي_بروكسيس_هتب_ديتيرمين_اوتجوينج_ستريمينج` | `asgiproxy.proxies.http.determine_outgoing_streaming` | دالة |
| `اسجيبروكسي_بروكسيس_هتب_ديتيرمين_ينكومينج_ستريمينج` | `asgiproxy.proxies.http.determine_incoming_streaming` | دالة |
| `اسجيبروكسي_بروكسيس_هتب_كونفيرت_بروكسي_ريسبونس_إلى_وسير_ريسبونس` | `asgiproxy.proxies.http.convert_proxy_response_to_user_response` | دالة |
| `اسجيبروكسي_بروكسيس_ويبسوكيت_بروكسي_ويبسوكيت` | `asgiproxy.proxies.websocket.proxy_websocket` | دالة |
| `اسجيبروكسي_بروكسيس_ويبسوكيت_ونكنون_ميساج` | `asgiproxy.proxies.websocket.UnknownMessage` | دالة |
| `اسجيبروكسي_بروكسيس_ويبسوكيت_ويب_سوكيت_بروكسي_كونتيكست` | `asgiproxy.proxies.websocket.WebSocketProxyContext` | دالة |
| `اسجيبروكسي_بروكسيس_ويبسوكيت_ويب_سوكيت_بروكسي_كونتيكست_سيند_كلينت_إلى_وبستريم` | `asgiproxy.proxies.websocket.WebSocketProxyContext.send_client_to_upstream` | دالة |
| `اسجيبروكسي_بروكسيس_ويبسوكيت_ويب_سوكيت_بروكسي_كونتيكست_سيند_وبستريم_إلى_كلينت` | `asgiproxy.proxies.websocket.WebSocketProxyContext.send_upstream_to_client` | دالة |
| `اسجيبروكسي_بروكسيس_ويبسوكيت_ويب_سوكيت_بروكسي_كونتيكست_كلينت_إلى_وبستريم_لوب` | `asgiproxy.proxies.websocket.WebSocketProxyContext.client_to_upstream_loop` | دالة |
| `اسجيبروكسي_بروكسيس_ويبسوكيت_ويب_سوكيت_بروكسي_كونتيكست_لوب` | `asgiproxy.proxies.websocket.WebSocketProxyContext.loop` | دالة |
| `اسجيبروكسي_بروكسيس_ويبسوكيت_ويب_سوكيت_بروكسي_كونتيكست_وبستريم_إلى_كلينت_لوب` | `asgiproxy.proxies.websocket.WebSocketProxyContext.upstream_to_client_loop` | دالة |
| `اسجيبروكسي_سيمبل_بروكسي_ماك_سيمبل_بروكسي_اب` | `asgiproxy.simple_proxy.make_simple_proxy_app` | دالة |
| `اسجيبروكسي_كونتيكست_بروكسي_كونتيكست` | `asgiproxy.context.ProxyContext` | دالة |
| `اسجيبروكسي_كونتيكست_بروكسي_كونتيكست_أغلق` | `asgiproxy.context.ProxyContext.close` | دالة |
| `اسجيبروكسي_وتيلس_ستريمس_اقرأ_تدفق_ين_تشونكس` | `asgiproxy.utils.streams.read_stream_in_chunks` | دالة |
| `اسجيبروكسي_بروكسيس_هتب_اوتجوينج_ستريمينج_ثريشولد` | `asgiproxy.proxies.http.OUTGOING_STREAMING_THRESHOLD` | ثابت |
| `اسجيبروكسي_بروكسيس_هتب_ينكومينج_ستريمينج_ثريشولد` | `asgiproxy.proxies.http.INCOMING_STREAMING_THRESHOLD` | ثابت |
