"""مولّد تلقائياً — مكتبة pytest_split_v2 لـ APL.

مكتبة pytest_split للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_split، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_SPLIT_V2_FUNCS = {
    "بيتيست_قسّم_الجوريثمس_الجوريثم_أساس": "pytest_split.algorithms.AlgorithmBase",
    "بيتيست_قسّم_الجوريثمس_الجوريثمس": "pytest_split.algorithms.Algorithms",
    "بيتيست_قسّم_الجوريثمس_الجوريثمس_ناميس": "pytest_split.algorithms.Algorithms.names",
    "بيتيست_قسّم_الجوريثمس_تيست_جمّع": "pytest_split.algorithms.TestGroup",
    "بيتيست_قسّم_الجوريثمس_دوراتيون_باسيد_تشونكس_الجوريثم": "pytest_split.algorithms.DurationBasedChunksAlgorithm",
    "بيتيست_قسّم_الجوريثمس_ليست_دوراتيون_الجوريثم": "pytest_split.algorithms.LeastDurationAlgorithm",
    "بيتيست_قسّم_بلوجين_أساس": "pytest_split.plugin.Base",
    "بيتيست_قسّم_بلوجين_بيتيست_ادوبتيون": "pytest_split.plugin.pytest_addoption",
    "بيتيست_قسّم_بلوجين_بيتيست_قسّم_بلوجين": "pytest_split.plugin.PytestSplitPlugin",
    "بيتيست_قسّم_بلوجين_بيتيست_قسّم_بلوجين_بيتيست_كوليكتيون_موديفيتيمس": "pytest_split.plugin.PytestSplitPlugin.pytest_collection_modifyitems",
    "بيتيست_قسّم_بلوجين_بيتيست_قسّم_ذاكرة_مؤقتة_بلوجين": "pytest_split.plugin.PytestSplitCachePlugin",
    "بيتيست_قسّم_بلوجين_بيتيست_قسّم_ذاكرة_مؤقتة_بلوجين_بيتيست_سيسيونفينيش": "pytest_split.plugin.PytestSplitCachePlugin.pytest_sessionfinish",
    "بيتيست_قسّم_بلوجين_بيتيست_كمدلين_مين": "pytest_split.plugin.pytest_cmdline_main",
    "بيتيست_قسّم_بلوجين_بيتيست_كونفيجور": "pytest_split.plugin.pytest_configure",
    "بيتيست_قسّم_كلي_قائمة_سلويست_تيستس": "pytest_split.cli.list_slowest_tests",
    "بيتيست_قسّم_يبينب_كومباتيبيليتي_ينسور_يبينب_كومباتيبيليتي": "pytest_split.ipynb_compatibility.ensure_ipynb_compatibility",
}

PYTEST_SPLIT_V2_CONSTS = {
    "بيتيست_قسّم_الجوريثمس_TYPE_تشيكينج": "pytest_split.algorithms.TYPE_CHECKING",
    "بيتيست_قسّم_بلوجين_STORE_دوراتيونس_SETUP_AND_تيردون_ثريشولد": "pytest_split.plugin.STORE_DURATIONS_SETUP_AND_TEARDOWN_THRESHOLD",
    "بيتيست_قسّم_بلوجين_TYPE_تشيكينج": "pytest_split.plugin.TYPE_CHECKING",
    "بيتيست_قسّم_كلي_TYPE_تشيكينج": "pytest_split.cli.TYPE_CHECKING",
    "بيتيست_قسّم_يبينب_كومباتيبيليتي_TYPE_تشيكينج": "pytest_split.ipynb_compatibility.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_split', 'pytest_split.algorithms', 'pytest_split.cli', 'pytest_split.ipynb_compatibility', 'pytest_split.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_split)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_SPLIT_V2_HELP = [
    "# pytest_split_v2 - مكتبة pytest_split للغة APL",
]

_PYTEST_SPLIT_V2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_split_v2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_SPLIT_V2_CONSTS:
        return PYTEST_SPLIT_V2_CONSTS[word]
    if word in PYTEST_SPLIT_V2_FUNCS:
        return PYTEST_SPLIT_V2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_SPLIT_V2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_SPLIT_V2_TOKEN.sub(_pytest_split_v2_replace, text)
