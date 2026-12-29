Last updated: 2026-12-06

# مكتبة s3scanner للغة APL

مكتبة S3Scanner للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `S3Scanner`.

## التثبيت

```
عمار مكتبة تحميل s3scanner
```

أو من داخل مشروعك:

```apl
استورد S3Scanner
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `S3Scanner`، فلازم تكون متسطبة:

```
pip install S3Scanner
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 24، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `S_3_سكانير_S_3_بوكيت_S_3_بوكيت` | `S3Scanner.S3Bucket.S3Bucket` | دالة |
| `S_3_سكانير_S_3_بوكيت_S_3_بوكيت_أضف_وبجيكت` | `S3Scanner.S3Bucket.S3Bucket.add_object` | دالة |
| `S_3_سكانير_S_3_بوكيت_S_3_بوكيت_جلب_هومان_ريدابل_بيرميسيونس` | `S3Scanner.S3Bucket.S3Bucket.get_human_readable_permissions` | دالة |
| `S_3_سكانير_S_3_بوكيت_S_3_بوكيت_جلب_هومان_ريدابل_حجم` | `S3Scanner.S3Bucket.S3Bucket.get_human_readable_size` | دالة |
| `S_3_سكانير_S_3_بوكيت_S_3_بوكيت_وبجيكت` | `S3Scanner.S3Bucket.S3BucketObject` | دالة |
| `S_3_سكانير_S_3_بوكيت_S_3_بوكيت_وبجيكت_جلب_هومان_ريدابل_حجم` | `S3Scanner.S3Bucket.S3BucketObject.get_human_readable_size` | دالة |
| `S_3_سكانير_S_3_بوكيت_بايتات_إلى_هومان_ريدابل` | `S3Scanner.S3Bucket.bytes_to_human_readable` | دالة |
| `S_3_سكانير_S_3_بوكيت_بوكيت_يكسيستس` | `S3Scanner.S3Bucket.BucketExists` | دالة |
| `S_3_سكانير_S_3_بوكيت_بيرميسيون` | `S3Scanner.S3Bucket.Permission` | دالة |
| `S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك` | `S3Scanner.S3Service.S3Service` | دالة |
| `S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_بارس_فاوند_اكل` | `S3Scanner.S3Service.S3Service.parse_found_acl` | دالة |
| `S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_تشيك_بوكيت_يكسيستس` | `S3Scanner.S3Service.S3Service.check_bucket_exists` | دالة |
| `S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_تشيك_بيرم_اقرأ` | `S3Scanner.S3Service.S3Service.check_perm_read` | دالة |
| `S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_تشيك_بيرم_اقرأ_اكل` | `S3Scanner.S3Service.S3Service.check_perm_read_acl` | دالة |
| `S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_تشيك_بيرم_اكتب` | `S3Scanner.S3Service.S3Service.check_perm_write` | دالة |
| `S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_تشيك_بيرم_اكتب_اكل` | `S3Scanner.S3Service.S3Service.check_perm_write_acl` | دالة |
| `S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_دونلود_ملف` | `S3Scanner.S3Service.S3Service.download_file` | دالة |
| `S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_فاليدات_يندبوينت_ورل` | `S3Scanner.S3Service.S3Service.validate_endpoint_url` | دالة |
| `S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_فرّغ_بوكيت_مولتيثريد` | `S3Scanner.S3Service.S3Service.dump_bucket_multithread` | دالة |
| `S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_هل_ساف_ملف_إلى_دونلود` | `S3Scanner.S3Service.S3Service.is_safe_file_to_download` | دالة |
| `S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_ينوميرات_بوكيت_وبجيكتس` | `S3Scanner.S3Service.S3Service.enumerate_bucket_objects` | دالة |
| `S_3_سكانير_يكسيبتيونس_اكسيس_دينيد_استثناء` | `S3Scanner.exceptions.AccessDeniedException` | دالة |
| `S_3_سكانير_يكسيبتيونس_بوكيت_ميغت_نوت_يكسيست_استثناء` | `S3Scanner.exceptions.BucketMightNotExistException` | دالة |
| `S_3_سكانير_يكسيبتيونس_ينفاليد_يندبوينت_استثناء` | `S3Scanner.exceptions.InvalidEndpointException` | دالة |
| `S_3_سكانير_S_3_سيرفيك_ALL_USERS_URI` | `S3Scanner.S3Service.ALL_USERS_URI` | ثابت |
| `S_3_سكانير_S_3_سيرفيك_AUTH_USERS_URI` | `S3Scanner.S3Service.AUTH_USERS_URI` | ثابت |
