"""مولّد تلقائياً — مكتبة mdx_include لـ APL.

مكتبة mdx_include للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mdx_include، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MDX_INCLUDE_FUNCS = {
    "مدكس_تضمين_مدكس_تضمين_تضمين_بريبروسيسور": "mdx_include.mdx_include.IncludePreprocessor",
    "مدكس_تضمين_مدكس_تضمين_تضمين_بريبروسيسور_جلب_ريكورسيف_كونتينت_قائمة": "mdx_include.mdx_include.IncludePreprocessor.get_recursive_content_list",
    "مدكس_تضمين_مدكس_تضمين_تضمين_بريبروسيسور_جلب_ريموت_كونتينت_قائمة": "mdx_include.mdx_include.IncludePreprocessor.get_remote_content_list",
    "مدكس_تضمين_مدكس_تضمين_تضمين_بريبروسيسور_جلب_لوكال_كونتينت_قائمة": "mdx_include.mdx_include.IncludePreprocessor.get_local_content_list",
    "مدكس_تضمين_مدكس_تضمين_تضمين_بريبروسيسور_شغّل": "mdx_include.mdx_include.IncludePreprocessor.run",
    "مدكس_تضمين_مدكس_تضمين_تضمين_بريبروسيسور_مدكس_تضمين_جلب_بروسيسيد_أسطر": "mdx_include.mdx_include.IncludePreprocessor.mdx_include_get_processed_lines",
    "مدكس_تضمين_مدكس_تضمين_تضمين_بريبروسيسور_مدكس_تضمين_جلب_سيكليك_ساف_بروسيسيد_سطر_قائمة": "mdx_include.mdx_include.IncludePreprocessor.mdx_include_get_cyclic_safe_processed_line_list",
    "مدكس_تضمين_مدكس_تضمين_تضمين_بريبروسيسور_مدكس_تضمين_جلب_كونتينت_ذاكرة_مؤقتة_ريموت": "mdx_include.mdx_include.IncludePreprocessor.mdx_include_get_content_cache_remote",
    "مدكس_تضمين_مدكس_تضمين_تضمين_بريبروسيسور_مدكس_تضمين_جلب_كونتينت_ذاكرة_مؤقتة_لوكال": "mdx_include.mdx_include.IncludePreprocessor.mdx_include_get_content_cache_local",
    "مدكس_تضمين_مدكس_تضمين_تضمين_بريبروسيسور_مدكس_تضمين_كونتينت_ذاكرة_مؤقتة_كلين_ريموت": "mdx_include.mdx_include.IncludePreprocessor.mdx_include_content_cache_clean_remote",
    "مدكس_تضمين_مدكس_تضمين_تضمين_بريبروسيسور_مدكس_تضمين_كونتينت_ذاكرة_مؤقتة_كلين_لوكال": "mdx_include.mdx_include.IncludePreprocessor.mdx_include_content_cache_clean_local",
    "مدكس_تضمين_مدكس_تضمين_تضمين_يكستينسيون": "mdx_include.mdx_include.IncludeExtension",
    "مدكس_تضمين_مدكس_تضمين_تضمين_يكستينسيون_ضبط_إعداد": "mdx_include.mdx_include.IncludeExtension.setConfig",
    "مدكس_تضمين_مدكس_تضمين_تضمين_يكستينسيون_مدّد_ماركدون": "mdx_include.mdx_include.IncludeExtension.extendMarkdown",
    "مدكس_تضمين_مدكس_تضمين_جلب_ريموت_كونتينت_قائمة": "mdx_include.mdx_include.get_remote_content_list",
    "مدكس_تضمين_مدكس_تضمين_جلب_لوكال_كونتينت_قائمة": "mdx_include.mdx_include.get_local_content_list",
    "مدكس_تضمين_مدكس_تضمين_ماك_يكستينسيون": "mdx_include.mdx_include.makeExtension",
    "مدكس_تضمين_مدكس_تضمين_ينكودينج_يكسيستس": "mdx_include.mdx_include.encoding_exists",
}

MDX_INCLUDE_CONSTS = {
    "مدكس_تضمين_مدكس_تضمين_لوجير_NAME": "mdx_include.mdx_include.LOGGER_NAME",
    "مدكس_تضمين_مدكس_تضمين_ماركدون_MAJOR": "mdx_include.mdx_include.MARKDOWN_MAJOR",
}

IMPORT_MODULES = ['mdx_include', 'mdx_include.mdx_include']
IMPORT_CHECK = r"(?<![\w.])(?:mdx_include)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MDX_INCLUDE_HELP = [
    "# mdx_include - مكتبة mdx_include للغة APL",
]

_MDX_INCLUDE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mdx_include_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MDX_INCLUDE_CONSTS:
        return MDX_INCLUDE_CONSTS[word]
    if word in MDX_INCLUDE_FUNCS:
        return MDX_INCLUDE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MDX_INCLUDE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MDX_INCLUDE_TOKEN.sub(_mdx_include_replace, text)
