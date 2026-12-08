"""مولّد تلقائياً — مكتبة yt_dlp_helper لـ APL.

مكتبة ytdlphelper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ytdlphelper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YT_DLP_HELPER_FUNCS = {
    "يتدلفيلبير_كلي_أضف_فورمات_رو": "ytdlphelper.cli.add_format_row",
    "يتدلفيلبير_كلي_تشيك_فور_وبداتيس": "ytdlphelper.cli.check_for_updates",
    "يتدلفيلبير_كلي_جد_بيست_فورمات": "ytdlphelper.cli.find_best_format",
    "يتدلفيلبير_كلي_جلب_فورمات_تابل": "ytdlphelper.cli.get_format_table",
    "يتدلفيلبير_كلي_جلب_يت_دلب_وبتس": "ytdlphelper.cli.get_yt_dlp_opts",
    "يتدلفيلبير_كلي_دونلود_بروجريس": "ytdlphelper.cli.DownloadProgress",
    "يتدلفيلبير_كلي_دونلود_بروجريس_دونلود_هوك": "ytdlphelper.cli.DownloadProgress.download_hook",
    "يتدلفيلبير_كلي_سانيتيز_فيلينام": "ytdlphelper.cli.sanitize_filename",
    "يتدلفيلبير_كلي_سيليكت_فورمات": "ytdlphelper.cli.select_format",
    "يتدلفيلبير_كلي_فورمات_حجم_ملف": "ytdlphelper.cli.format_filesize",
    "يتدلفيلبير_كلي_كونفيرت_فيديو": "ytdlphelper.cli.convert_video",
    "يتدلفيلبير_كلي_ماك_جسون_سيرياليزابل": "ytdlphelper.cli.make_json_serializable",
    "يتدلفيلبير_كلي_مين": "ytdlphelper.cli.main",
}

YT_DLP_HELPER_CONSTS = {
}

IMPORT_MODULES = ['ytdlphelper', 'ytdlphelper.cli']
IMPORT_CHECK = r"(?<![\w.])(?:ytdlphelper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YT_DLP_HELPER_HELP = [
    "# yt_dlp_helper - مكتبة ytdlphelper للغة APL",
]

_YT_DLP_HELPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yt_dlp_helper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YT_DLP_HELPER_CONSTS:
        return YT_DLP_HELPER_CONSTS[word]
    if word in YT_DLP_HELPER_FUNCS:
        return YT_DLP_HELPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YT_DLP_HELPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YT_DLP_HELPER_TOKEN.sub(_yt_dlp_helper_replace, text)
