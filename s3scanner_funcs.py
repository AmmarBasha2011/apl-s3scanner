"""مولّد تلقائياً — مكتبة s3scanner لـ APL.

مكتبة S3Scanner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية S3Scanner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

S3SCANNER_FUNCS = {
    "S_3_سكانير_S_3_بوكيت_S_3_بوكيت": "S3Scanner.S3Bucket.S3Bucket",
    "S_3_سكانير_S_3_بوكيت_S_3_بوكيت_أضف_وبجيكت": "S3Scanner.S3Bucket.S3Bucket.add_object",
    "S_3_سكانير_S_3_بوكيت_S_3_بوكيت_جلب_هومان_ريدابل_بيرميسيونس": "S3Scanner.S3Bucket.S3Bucket.get_human_readable_permissions",
    "S_3_سكانير_S_3_بوكيت_S_3_بوكيت_جلب_هومان_ريدابل_حجم": "S3Scanner.S3Bucket.S3Bucket.get_human_readable_size",
    "S_3_سكانير_S_3_بوكيت_S_3_بوكيت_وبجيكت": "S3Scanner.S3Bucket.S3BucketObject",
    "S_3_سكانير_S_3_بوكيت_S_3_بوكيت_وبجيكت_جلب_هومان_ريدابل_حجم": "S3Scanner.S3Bucket.S3BucketObject.get_human_readable_size",
    "S_3_سكانير_S_3_بوكيت_بايتات_إلى_هومان_ريدابل": "S3Scanner.S3Bucket.bytes_to_human_readable",
    "S_3_سكانير_S_3_بوكيت_بوكيت_يكسيستس": "S3Scanner.S3Bucket.BucketExists",
    "S_3_سكانير_S_3_بوكيت_بيرميسيون": "S3Scanner.S3Bucket.Permission",
    "S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك": "S3Scanner.S3Service.S3Service",
    "S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_بارس_فاوند_اكل": "S3Scanner.S3Service.S3Service.parse_found_acl",
    "S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_تشيك_بوكيت_يكسيستس": "S3Scanner.S3Service.S3Service.check_bucket_exists",
    "S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_تشيك_بيرم_اقرأ": "S3Scanner.S3Service.S3Service.check_perm_read",
    "S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_تشيك_بيرم_اقرأ_اكل": "S3Scanner.S3Service.S3Service.check_perm_read_acl",
    "S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_تشيك_بيرم_اكتب": "S3Scanner.S3Service.S3Service.check_perm_write",
    "S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_تشيك_بيرم_اكتب_اكل": "S3Scanner.S3Service.S3Service.check_perm_write_acl",
    "S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_دونلود_ملف": "S3Scanner.S3Service.S3Service.download_file",
    "S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_فاليدات_يندبوينت_ورل": "S3Scanner.S3Service.S3Service.validate_endpoint_url",
    "S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_فرّغ_بوكيت_مولتيثريد": "S3Scanner.S3Service.S3Service.dump_bucket_multithread",
    "S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_هل_ساف_ملف_إلى_دونلود": "S3Scanner.S3Service.S3Service.is_safe_file_to_download",
    "S_3_سكانير_S_3_سيرفيك_S_3_سيرفيك_ينوميرات_بوكيت_وبجيكتس": "S3Scanner.S3Service.S3Service.enumerate_bucket_objects",
    "S_3_سكانير_يكسيبتيونس_اكسيس_دينيد_استثناء": "S3Scanner.exceptions.AccessDeniedException",
    "S_3_سكانير_يكسيبتيونس_بوكيت_ميغت_نوت_يكسيست_استثناء": "S3Scanner.exceptions.BucketMightNotExistException",
    "S_3_سكانير_يكسيبتيونس_ينفاليد_يندبوينت_استثناء": "S3Scanner.exceptions.InvalidEndpointException",
}

S3SCANNER_CONSTS = {
    "S_3_سكانير_S_3_سيرفيك_ALL_USERS_URI": "S3Scanner.S3Service.ALL_USERS_URI",
    "S_3_سكانير_S_3_سيرفيك_AUTH_USERS_URI": "S3Scanner.S3Service.AUTH_USERS_URI",
}

IMPORT_MODULES = ['S3Scanner', 'S3Scanner.S3Bucket', 'S3Scanner.S3Service', 'S3Scanner.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:S3Scanner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

S3SCANNER_HELP = [
    "# s3scanner - مكتبة S3Scanner للغة APL",
]

_S3SCANNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _s3scanner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in S3SCANNER_CONSTS:
        return S3SCANNER_CONSTS[word]
    if word in S3SCANNER_FUNCS:
        return S3SCANNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def S3SCANNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _S3SCANNER_TOKEN.sub(_s3scanner_replace, text)
