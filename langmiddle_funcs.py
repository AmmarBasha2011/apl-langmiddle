"""مولّد تلقائياً — مكتبة langmiddle لـ APL.

مكتبة langmiddle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langmiddle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGMIDDLE_FUNCS = {
    "لانجميدل_إعداد_ستوراج_إعداد": "langmiddle.config.StorageConfig",
    "لانجميدل_إعداد_ستوراج_إعداد_إلى_كوارجس": "langmiddle.config.StorageConfig.to_kwargs",
    "لانجميدل_ميموري_فاكتس_ماناجير_ابلي_فاكت_اكتيونس": "langmiddle.memory.facts_manager.apply_fact_actions",
    "لانجميدل_ميموري_فاكتس_ماناجير_بريك_كويري_ينتو_اتوميك": "langmiddle.memory.facts_manager.break_query_into_atomic",
    "لانجميدل_ميموري_فاكتس_ماناجير_جلب_اكتيونس": "langmiddle.memory.facts_manager.get_actions",
    "لانجميدل_ميموري_فاكتس_ماناجير_جينيرات_فاكت_كويس": "langmiddle.memory.facts_manager.generate_fact_cues",
    "لانجميدل_ميموري_فاكتس_ماناجير_فورماتيد_فاكتس": "langmiddle.memory.facts_manager.formatted_facts",
    "لانجميدل_ميموري_فاكتس_ماناجير_كويري_يكسيستينج_فاكتس": "langmiddle.memory.facts_manager.query_existing_facts",
    "لانجميدل_ميموري_فاكتس_ماناجير_ميساجيس_سوماري": "langmiddle.memory.facts_manager.messages_summary",
    "لانجميدل_ميموري_فاكتس_ماناجير_يكستراكت_فاكتس": "langmiddle.memory.facts_manager.extract_facts",
    "لانجميدل_ميموري_فاكتس_موديلس_اتوميك_كويريس": "langmiddle.memory.facts_models.AtomicQueries",
    "لانجميدل_ميموري_فاكتس_موديلس_اكتيون_عنصر": "langmiddle.memory.facts_models.ActionItem",
    "لانجميدل_ميموري_فاكتس_موديلس_فاكت_عنصر": "langmiddle.memory.facts_models.FactItem",
    "لانجميدل_ميموري_فاكتس_موديلس_فاكتس_اكتيونس": "langmiddle.memory.facts_models.FactsActions",
    "لانجميدل_ميموري_فاكتس_موديلس_كورينت_عنصر": "langmiddle.memory.facts_models.CurrentItem",
    "لانجميدل_ميموري_فاكتس_موديلس_كورينت_فاكتس": "langmiddle.memory.facts_models.CurrentFacts",
    "لانجميدل_ميموري_فاكتس_موديلس_كويس_ريسبونس": "langmiddle.memory.facts_models.CuesResponse",
    "لانجميدل_ميموري_فاكتس_موديلس_ميساجيس_سوماري": "langmiddle.memory.facts_models.MessagesSummary",
    "لانجميدل_ميموري_فاكتس_موديلس_يكستراكتيد_فاكتس": "langmiddle.memory.facts_models.ExtractedFacts",
    "لانجميدل_وتيلس_تسجيل_JSON_فورماتير": "langmiddle.utils.logging.JSONFormatter",
    "لانجميدل_وتيلس_تسجيل_JSON_فورماتير_فورمات": "langmiddle.utils.logging.JSONFormatter.format",
    "لانجميدل_وتيلس_تسجيل_جلب_جراف_لوجير": "langmiddle.utils.logging.get_graph_logger",
    "لانجميدل_وتيلس_تسجيل_جلب_ينفيرونمينت": "langmiddle.utils.logging.get_environment",
    "لانجميدل_وتيلس_تسجيل_خطأ": "langmiddle.utils.logging.error",
    "لانجميدل_وتيلس_تسجيل_ديبوج": "langmiddle.utils.logging.debug",
    "لانجميدل_وتيلس_تسجيل_سجل_كابتورينج_هاندلير": "langmiddle.utils.logging.LogCapturingHandler",
    "لانجميدل_وتيلس_تسجيل_سجل_كابتورينج_هاندلير_امسح_ميساجيس": "langmiddle.utils.logging.LogCapturingHandler.clear_messages",
    "لانجميدل_وتيلس_تسجيل_سجل_كابتورينج_هاندلير_جلب_ميساجيس": "langmiddle.utils.logging.LogCapturingHandler.get_messages",
    "لانجميدل_وتيلس_تسجيل_سجل_كابتورينج_هاندلير_يميت": "langmiddle.utils.logging.LogCapturingHandler.emit",
    "لانجميدل_وتيلس_تسجيل_سيتوب_لوجير": "langmiddle.utils.logging.setup_logger",
    "لانجميدل_وتيلس_تسجيل_كريتيكال": "langmiddle.utils.logging.critical",
    "لانجميدل_وتيلس_تسجيل_كولوريد_فورماتير": "langmiddle.utils.logging.ColoredFormatter",
    "لانجميدل_وتيلس_تسجيل_كولوريد_فورماتير_فورمات": "langmiddle.utils.logging.ColoredFormatter.format",
    "لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور": "langmiddle.utils.logging.LoggerWithCapture",
    "لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_امسح_ميساجيس": "langmiddle.utils.logging.LoggerWithCapture.clear_messages",
    "لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_جلب_كل_ميساجيس": "langmiddle.utils.logging.LoggerWithCapture.get_all_messages",
    "لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_خطأ": "langmiddle.utils.logging.LoggerWithCapture.error",
    "لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_ديبوج": "langmiddle.utils.logging.LoggerWithCapture.debug",
    "لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_كريتيكال": "langmiddle.utils.logging.LoggerWithCapture.critical",
    "لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_معلومات": "langmiddle.utils.logging.LoggerWithCapture.info",
    "لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_وارنينج": "langmiddle.utils.logging.LoggerWithCapture.warning",
    "لانجميدل_وتيلس_تسجيل_معلومات": "langmiddle.utils.logging.info",
    "لانجميدل_وتيلس_تسجيل_هل_برودوكتيون": "langmiddle.utils.logging.is_production",
    "لانجميدل_وتيلس_تسجيل_وارنينج": "langmiddle.utils.logging.warning",
    "لانجميدل_وتيلس_رونتيم_اوث_ستوراج": "langmiddle.utils.runtime.auth_storage",
    "لانجميدل_وتيلس_رونتيم_جلب_وسير_يد": "langmiddle.utils.runtime.get_user_id",
    "لانجميدل_وتيلس_ميساجيس_صفّي_تول_ميساجيس": "langmiddle.utils.messages.filter_tool_messages",
    "لانجميدل_وتيلس_ميساجيس_قسّم_ميساجيس": "langmiddle.utils.messages.split_messages",
    "لانجميدل_وتيلس_ميساجيس_ميساج_نص_كونتينتس": "langmiddle.utils.messages.message_string_contents",
    "لانجميدل_وتيلس_ميساجيس_هل_تول_ميساج": "langmiddle.utils.messages.is_tool_message",
    "لانجميدل_وتيلس_ميساجيس_يمبيد_ميساجيس": "langmiddle.utils.messages.embed_messages",
}

LANGMIDDLE_CONSTS = {
    "لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_BASIC_INFO_ينجيكتور": "langmiddle.memory.facts_prompts.DEFAULT_BASIC_INFO_INJECTOR",
    "لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_CUES_برودوسير": "langmiddle.memory.facts_prompts.DEFAULT_CUES_PRODUCER",
    "لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_FACTS_وبداتير": "langmiddle.memory.facts_prompts.DEFAULT_FACTS_UPDATER",
    "لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_FACTS_يكستراكتور": "langmiddle.memory.facts_prompts.DEFAULT_FACTS_EXTRACTOR",
    "لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_FACTS_ينجيكتور": "langmiddle.memory.facts_prompts.DEFAULT_FACTS_INJECTOR",
    "لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_PREV_سوماري": "langmiddle.memory.facts_prompts.DEFAULT_PREV_SUMMARY",
    "لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_QUERY_بريكير": "langmiddle.memory.facts_prompts.DEFAULT_QUERY_BREAKER",
    "لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_SMITH_وبداتير": "langmiddle.memory.facts_prompts.DEFAULT_SMITH_UPDATER",
    "لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_SMITH_يكستراكتور": "langmiddle.memory.facts_prompts.DEFAULT_SMITH_EXTRACTOR",
    "لانجميدل_ميموري_فاكتس_ماناجير_TYPE_تشيكينج": "langmiddle.memory.facts_manager.TYPE_CHECKING",
    "لانجميدل_ميموري_فاكتس_ماناجير_افتراضي_CUES_برودوسير": "langmiddle.memory.facts_manager.DEFAULT_CUES_PRODUCER",
    "لانجميدل_ميموري_فاكتس_ماناجير_افتراضي_FACTS_وبداتير": "langmiddle.memory.facts_manager.DEFAULT_FACTS_UPDATER",
    "لانجميدل_ميموري_فاكتس_ماناجير_افتراضي_FACTS_يكستراكتور": "langmiddle.memory.facts_manager.DEFAULT_FACTS_EXTRACTOR",
    "لانجميدل_ميموري_فاكتس_ماناجير_افتراضي_PREV_سوماري": "langmiddle.memory.facts_manager.DEFAULT_PREV_SUMMARY",
    "لانجميدل_ميموري_فاكتس_ماناجير_افتراضي_QUERY_بريكير": "langmiddle.memory.facts_manager.DEFAULT_QUERY_BREAKER",
    "لانجميدل_ميموري_فاكتس_ماناجير_افتراضي_سوماري_برومبت": "langmiddle.memory.facts_manager.DEFAULT_SUMMARY_PROMPT",
    "لانجميدل_وتيلس_رونتيم_TYPE_تشيكينج": "langmiddle.utils.runtime.TYPE_CHECKING",
}

IMPORT_MODULES = ['langmiddle', 'langmiddle.config', 'langmiddle.memory.facts_manager', 'langmiddle.memory.facts_models', 'langmiddle.memory.facts_prompts', 'langmiddle.utils.logging', 'langmiddle.utils.messages', 'langmiddle.utils.runtime']
IMPORT_CHECK = r"(?<![\w.])(?:langmiddle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGMIDDLE_HELP = [
    "# langmiddle - مكتبة langmiddle للغة APL",
]

_LANGMIDDLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langmiddle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGMIDDLE_CONSTS:
        return LANGMIDDLE_CONSTS[word]
    if word in LANGMIDDLE_FUNCS:
        return LANGMIDDLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGMIDDLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGMIDDLE_TOKEN.sub(_langmiddle_replace, text)
