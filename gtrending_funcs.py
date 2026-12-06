"""مولّد تلقائياً — مكتبة gtrending لـ APL.

مكتبة gtrending للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gtrending، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GTRENDING_FUNCS = {
    "جتريندينج_باراموتيلس_تشيك_سبوكين_لانجواج": "gtrending.paramutils.check_spoken_language",
    "جتريندينج_باراموتيلس_تشيك_سبوكين_لانجواج_اسم": "gtrending.paramutils.check_spoken_language_name",
    "جتريندينج_باراموتيلس_تشيك_سبوكين_لانجواج_كود": "gtrending.paramutils.check_spoken_language_code",
    "جتريندينج_باراموتيلس_تشيك_سينك": "gtrending.paramutils.check_since",
    "جتريندينج_باراموتيلس_تشيك_لانجواج": "gtrending.paramutils.check_language",
    "جتريندينج_باراموتيلس_سبوكين_لانجواجيس_قائمة": "gtrending.paramutils.spoken_languages_list",
    "جتريندينج_باراموتيلس_سبوكين_لانجواجيس_قاموس": "gtrending.paramutils.spoken_languages_dict",
    "جتريندينج_باراموتيلس_سبوكين_لانجواجيس_كوديس": "gtrending.paramutils.spoken_languages_codes",
    "جتريندينج_باراموتيلس_سبوكين_لانجواجيس_ناميس": "gtrending.paramutils.spoken_languages_names",
    "جتريندينج_باراموتيلس_كونفيرت_سبوكين_لانجواج_اسم_إلى_كود": "gtrending.paramutils.convert_spoken_language_name_to_code",
    "جتريندينج_باراموتيلس_كونفيرت_لانجواج_اسم_إلى_بارام": "gtrending.paramutils.convert_language_name_to_param",
    "جتريندينج_باراموتيلس_لانجواجيس_بارامس": "gtrending.paramutils.languages_params",
    "جتريندينج_باراموتيلس_لانجواجيس_قائمة": "gtrending.paramutils.languages_list",
    "جتريندينج_باراموتيلس_لانجواجيس_قاموس": "gtrending.paramutils.languages_dict",
    "جتريندينج_باراموتيلس_لانجواجيس_ناميس": "gtrending.paramutils.languages_names",
    "جتريندينج_سكراب_سكراب_ديفيلوبيرس": "gtrending.scrape.scrape_developers",
    "جتريندينج_سكراب_سكراب_ريبوس": "gtrending.scrape.scrape_repos",
    "جتريندينج_فيتش_فيتش_ديفيلوبيرس": "gtrending.fetch.fetch_developers",
    "جتريندينج_فيتش_فيتش_ريبوس": "gtrending.fetch.fetch_repos",
    "جتريندينج_كلي_برينت_جسون": "gtrending.cli.print_json",
    "جتريندينج_كلي_ريبر_ديفيلوبير": "gtrending.cli.repr_developer",
    "جتريندينج_كلي_ريبر_ريبو": "gtrending.cli.repr_repo",
    "جتريندينج_كلي_ريبر_عنصر": "gtrending.cli.repr_item",
    "جتريندينج_كلي_شو_ديفيلوبيرس": "gtrending.cli.show_developers",
    "جتريندينج_كلي_شو_ريبوس": "gtrending.cli.show_repos",
    "جتريندينج_كلي_شو_سبوكين_لانجس": "gtrending.cli.show_spoken_langs",
    "جتريندينج_كلي_شو_لانجس": "gtrending.cli.show_langs",
    "جتريندينج_كلي_مين": "gtrending.cli.main",
}

GTRENDING_CONSTS = {
    "جتريندينج_سكراب_غتريندينج_URL": "gtrending.scrape.GHTRENDING_URL",
}

IMPORT_MODULES = ['gtrending', 'gtrending.cli', 'gtrending.fetch', 'gtrending.paramutils', 'gtrending.scrape']
IMPORT_CHECK = r"(?<![\w.])(?:gtrending)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GTRENDING_HELP = [
    "# gtrending - مكتبة gtrending للغة APL",
]

_GTRENDING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gtrending_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GTRENDING_CONSTS:
        return GTRENDING_CONSTS[word]
    if word in GTRENDING_FUNCS:
        return GTRENDING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GTRENDING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GTRENDING_TOKEN.sub(_gtrending_replace, text)
