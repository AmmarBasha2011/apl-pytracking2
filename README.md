# مكتبة pytracking2 للغة APL

مكتبة pytracking للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytracking`.

## التثبيت

```
عمار مكتبة تحميل pytracking2
```

أو من داخل مشروعك:

```apl
استورد pytracking
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytracking`، فلازم تكون متسطبة:

```
pip install pytracking2
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 25، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتراكينج_تراكينج_تراكينج_نتيجة` | `pytracking.tracking.TrackingResult` | دالة |
| `بيتراكينج_تراكينج_تراكينج_نتيجة_JSON` | `pytracking.tracking.TrackingResultJSON` | دالة |
| `بيتراكينج_تراكينج_تراكينج_نتيجة_إلى_جسون_قاموس` | `pytracking.tracking.TrackingResult.to_json_dict` | دالة |
| `بيتراكينج_تراكينج_جلب_افتح_تراكينج_بيكسيل` | `pytracking.tracking.get_open_tracking_pixel` | دالة |
| `بيتراكينج_تراكينج_جلب_افتح_تراكينج_نتيجة` | `pytracking.tracking.get_open_tracking_result` | دالة |
| `بيتراكينج_تراكينج_جلب_افتح_تراكينج_ورل` | `pytracking.tracking.get_open_tracking_url` | دالة |
| `بيتراكينج_تراكينج_جلب_افتح_تراكينج_ورل_مسار` | `pytracking.tracking.get_open_tracking_url_path` | دالة |
| `بيتراكينج_تراكينج_جلب_كليك_تراكينج_نتيجة` | `pytracking.tracking.get_click_tracking_result` | دالة |
| `بيتراكينج_تراكينج_جلب_كليك_تراكينج_ورل` | `pytracking.tracking.get_click_tracking_url` | دالة |
| `بيتراكينج_تراكينج_جلب_كليك_تراكينج_ورل_مسار` | `pytracking.tracking.get_click_tracking_url_path` | دالة |
| `بيتراكينج_تراكينج_جلب_كونفيجوراتيون` | `pytracking.tracking.get_configuration` | دالة |
| `بيتراكينج_تراكينج_كونفيجوراتيون` | `pytracking.tracking.Configuration` | دالة |
| `بيتراكينج_تراكينج_كونفيجوراتيون_جلب_افتح_تراكينج_ورل` | `pytracking.tracking.Configuration.get_open_tracking_url` | دالة |
| `بيتراكينج_تراكينج_كونفيجوراتيون_جلب_افتح_تراكينج_ورل_فروم_بيانات_نص` | `pytracking.tracking.Configuration.get_open_tracking_url_from_data_str` | دالة |
| `بيتراكينج_تراكينج_كونفيجوراتيون_جلب_افتح_تراكينج_ورل_مسار` | `pytracking.tracking.Configuration.get_open_tracking_url_path` | دالة |
| `بيتراكينج_تراكينج_كونفيجوراتيون_جلب_بيانات_إلى_يمبيد` | `pytracking.tracking.Configuration.get_data_to_embed` | دالة |
| `بيتراكينج_تراكينج_كونفيجوراتيون_جلب_تراكينج_نتيجة` | `pytracking.tracking.Configuration.get_tracking_result` | دالة |
| `بيتراكينج_تراكينج_كونفيجوراتيون_جلب_كليك_تراكينج_ورل` | `pytracking.tracking.Configuration.get_click_tracking_url` | دالة |
| `بيتراكينج_تراكينج_كونفيجوراتيون_جلب_كليك_تراكينج_ورل_فروم_بيانات_نص` | `pytracking.tracking.Configuration.get_click_tracking_url_from_data_str` | دالة |
| `بيتراكينج_تراكينج_كونفيجوراتيون_جلب_كليك_تراكينج_ورل_مسار` | `pytracking.tracking.Configuration.get_click_tracking_url_path` | دالة |
| `بيتراكينج_تراكينج_كونفيجوراتيون_جلب_ورل_ينكوديد_بيانات_نص` | `pytracking.tracking.Configuration.get_url_encoded_data_str` | دالة |
| `بيتراكينج_تراكينج_كونفيجوراتيون_ذاكرة_مؤقتة_ينكريبتيون_مفتاح` | `pytracking.tracking.Configuration.cache_encryption_key` | دالة |
| `بيتراكينج_تراكينج_كونفيجوراتيون_ميرج_ويث_كوارجس` | `pytracking.tracking.Configuration.merge_with_kwargs` | دالة |
| `بيتراكينج_هتمل_ادابت_هتمل` | `pytracking.html.adapt_html` | دالة |
| `بيتراكينج_ويبهوك_سيند_ويبهوك` | `pytracking.webhook.send_webhook` | دالة |
| `بيتراكينج_PNG_MIME_TYPE` | `pytracking.PNG_MIME_TYPE` | ثابت |
| `بيتراكينج_افتراضي_مهلة_ثوانٍ` | `pytracking.DEFAULT_TIMEOUT_SECONDS` | ثابت |
| `بيتراكينج_تراكينج_PIXEL` | `pytracking.TRACKING_PIXEL` | ثابت |
| `بيتراكينج_تراكينج_PNG_MIME_TYPE` | `pytracking.tracking.PNG_MIME_TYPE` | ثابت |
| `بيتراكينج_تراكينج_افتراضي_مهلة_ثوانٍ` | `pytracking.tracking.DEFAULT_TIMEOUT_SECONDS` | ثابت |
| `بيتراكينج_تراكينج_تراكينج_PIXEL` | `pytracking.tracking.TRACKING_PIXEL` | ثابت |
