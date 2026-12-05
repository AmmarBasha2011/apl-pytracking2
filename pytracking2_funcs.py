"""مولّد تلقائياً — مكتبة pytracking2 لـ APL.

مكتبة pytracking للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytracking، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTRACKING2_FUNCS = {
    "بيتراكينج_تراكينج_تراكينج_نتيجة": "pytracking.tracking.TrackingResult",
    "بيتراكينج_تراكينج_تراكينج_نتيجة_JSON": "pytracking.tracking.TrackingResultJSON",
    "بيتراكينج_تراكينج_تراكينج_نتيجة_إلى_جسون_قاموس": "pytracking.tracking.TrackingResult.to_json_dict",
    "بيتراكينج_تراكينج_جلب_افتح_تراكينج_بيكسيل": "pytracking.tracking.get_open_tracking_pixel",
    "بيتراكينج_تراكينج_جلب_افتح_تراكينج_نتيجة": "pytracking.tracking.get_open_tracking_result",
    "بيتراكينج_تراكينج_جلب_افتح_تراكينج_ورل": "pytracking.tracking.get_open_tracking_url",
    "بيتراكينج_تراكينج_جلب_افتح_تراكينج_ورل_مسار": "pytracking.tracking.get_open_tracking_url_path",
    "بيتراكينج_تراكينج_جلب_كليك_تراكينج_نتيجة": "pytracking.tracking.get_click_tracking_result",
    "بيتراكينج_تراكينج_جلب_كليك_تراكينج_ورل": "pytracking.tracking.get_click_tracking_url",
    "بيتراكينج_تراكينج_جلب_كليك_تراكينج_ورل_مسار": "pytracking.tracking.get_click_tracking_url_path",
    "بيتراكينج_تراكينج_جلب_كونفيجوراتيون": "pytracking.tracking.get_configuration",
    "بيتراكينج_تراكينج_كونفيجوراتيون": "pytracking.tracking.Configuration",
    "بيتراكينج_تراكينج_كونفيجوراتيون_جلب_افتح_تراكينج_ورل": "pytracking.tracking.Configuration.get_open_tracking_url",
    "بيتراكينج_تراكينج_كونفيجوراتيون_جلب_افتح_تراكينج_ورل_فروم_بيانات_نص": "pytracking.tracking.Configuration.get_open_tracking_url_from_data_str",
    "بيتراكينج_تراكينج_كونفيجوراتيون_جلب_افتح_تراكينج_ورل_مسار": "pytracking.tracking.Configuration.get_open_tracking_url_path",
    "بيتراكينج_تراكينج_كونفيجوراتيون_جلب_بيانات_إلى_يمبيد": "pytracking.tracking.Configuration.get_data_to_embed",
    "بيتراكينج_تراكينج_كونفيجوراتيون_جلب_تراكينج_نتيجة": "pytracking.tracking.Configuration.get_tracking_result",
    "بيتراكينج_تراكينج_كونفيجوراتيون_جلب_كليك_تراكينج_ورل": "pytracking.tracking.Configuration.get_click_tracking_url",
    "بيتراكينج_تراكينج_كونفيجوراتيون_جلب_كليك_تراكينج_ورل_فروم_بيانات_نص": "pytracking.tracking.Configuration.get_click_tracking_url_from_data_str",
    "بيتراكينج_تراكينج_كونفيجوراتيون_جلب_كليك_تراكينج_ورل_مسار": "pytracking.tracking.Configuration.get_click_tracking_url_path",
    "بيتراكينج_تراكينج_كونفيجوراتيون_جلب_ورل_ينكوديد_بيانات_نص": "pytracking.tracking.Configuration.get_url_encoded_data_str",
    "بيتراكينج_تراكينج_كونفيجوراتيون_ذاكرة_مؤقتة_ينكريبتيون_مفتاح": "pytracking.tracking.Configuration.cache_encryption_key",
    "بيتراكينج_تراكينج_كونفيجوراتيون_ميرج_ويث_كوارجس": "pytracking.tracking.Configuration.merge_with_kwargs",
    "بيتراكينج_هتمل_ادابت_هتمل": "pytracking.html.adapt_html",
    "بيتراكينج_ويبهوك_سيند_ويبهوك": "pytracking.webhook.send_webhook",
}

PYTRACKING2_CONSTS = {
    "بيتراكينج_PNG_MIME_TYPE": "pytracking.PNG_MIME_TYPE",
    "بيتراكينج_افتراضي_مهلة_ثوانٍ": "pytracking.DEFAULT_TIMEOUT_SECONDS",
    "بيتراكينج_تراكينج_PIXEL": "pytracking.TRACKING_PIXEL",
    "بيتراكينج_تراكينج_PNG_MIME_TYPE": "pytracking.tracking.PNG_MIME_TYPE",
    "بيتراكينج_تراكينج_افتراضي_مهلة_ثوانٍ": "pytracking.tracking.DEFAULT_TIMEOUT_SECONDS",
    "بيتراكينج_تراكينج_تراكينج_PIXEL": "pytracking.tracking.TRACKING_PIXEL",
}

IMPORT_MODULES = ['pytracking', 'pytracking.html', 'pytracking.tracking', 'pytracking.webhook']
IMPORT_CHECK = r"(?<![\w.])(?:pytracking)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTRACKING2_HELP = [
    "# pytracking2 - مكتبة pytracking للغة APL",
]

_PYTRACKING2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytracking2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTRACKING2_CONSTS:
        return PYTRACKING2_CONSTS[word]
    if word in PYTRACKING2_FUNCS:
        return PYTRACKING2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTRACKING2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTRACKING2_TOKEN.sub(_pytracking2_replace, text)
