"""مولّد تلقائياً — مكتبة ai_edge_model_explorer_adapter لـ APL.

مكتبة ai_edge_model_explorer_adapter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ai_edge_model_explorer_adapter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AI_EDGE_MODEL_EXPLORER_ADAPTER_FUNCS = {
    "ي_يدج_موديل_يكسبلورير_ادابتير_فيسواليز_إعداد": "ai_edge_model_explorer_adapter.VisualizeConfig",
    "ي_يدج_موديل_يكسبلورير_ادابتير_فيسواليز_إعداد_إلى_ك_ستروكت": "ai_edge_model_explorer_adapter.VisualizeConfig.to_c_struct",
    "ي_يدج_موديل_يكسبلورير_ادابتير_كونفيرت_جراف_ديف_ديريكتلي_إلى_جسون": "ai_edge_model_explorer_adapter.ConvertGraphDefDirectlyToJson",
    "ي_يدج_موديل_يكسبلورير_ادابتير_كونفيرت_سافيد_موديل_إلى_جسون": "ai_edge_model_explorer_adapter.ConvertSavedModelToJson",
    "ي_يدج_موديل_يكسبلورير_ادابتير_كونفيرت_سافيد_موديل_ديريكتلي_إلى_جسون": "ai_edge_model_explorer_adapter.ConvertSavedModelDirectlyToJson",
    "ي_يدج_موديل_يكسبلورير_ادابتير_كونفيرت_فلاتبوفير_إلى_جسون": "ai_edge_model_explorer_adapter.ConvertFlatbufferToJson",
    "ي_يدج_موديل_يكسبلورير_ادابتير_كونفيرت_فلاتبوفير_ديريكتلي_إلى_جسون": "ai_edge_model_explorer_adapter.ConvertFlatbufferDirectlyToJson",
    "ي_يدج_موديل_يكسبلورير_ادابتير_كونفيرت_ملير_إلى_جسون": "ai_edge_model_explorer_adapter.ConvertMlirToJson",
}

AI_EDGE_MODEL_EXPLORER_ADAPTER_CONSTS = {
}

IMPORT_MODULES = ['ai_edge_model_explorer_adapter']
IMPORT_CHECK = r"(?<![\w.])(?:ai_edge_model_explorer_adapter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AI_EDGE_MODEL_EXPLORER_ADAPTER_HELP = [
    "# ai_edge_model_explorer_adapter - مكتبة ai_edge_model_explorer_adapter للغة APL",
]

_AI_EDGE_MODEL_EXPLORER_ADAPTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ai_edge_model_explorer_adapter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AI_EDGE_MODEL_EXPLORER_ADAPTER_CONSTS:
        return AI_EDGE_MODEL_EXPLORER_ADAPTER_CONSTS[word]
    if word in AI_EDGE_MODEL_EXPLORER_ADAPTER_FUNCS:
        return AI_EDGE_MODEL_EXPLORER_ADAPTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AI_EDGE_MODEL_EXPLORER_ADAPTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AI_EDGE_MODEL_EXPLORER_ADAPTER_TOKEN.sub(_ai_edge_model_explorer_adapter_replace, text)
