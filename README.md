# مكتبة langmiddle للغة APL

مكتبة langmiddle للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `langmiddle`.

## التثبيت

```
عمار مكتبة تحميل langmiddle
```

أو من داخل مشروعك:

```apl
استورد langmiddle
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `langmiddle`، فلازم تكون متسطبة:

```
pip install langmiddle
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 51، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لانجميدل_إعداد_ستوراج_إعداد` | `langmiddle.config.StorageConfig` | دالة |
| `لانجميدل_إعداد_ستوراج_إعداد_إلى_كوارجس` | `langmiddle.config.StorageConfig.to_kwargs` | دالة |
| `لانجميدل_ميموري_فاكتس_ماناجير_ابلي_فاكت_اكتيونس` | `langmiddle.memory.facts_manager.apply_fact_actions` | دالة |
| `لانجميدل_ميموري_فاكتس_ماناجير_بريك_كويري_ينتو_اتوميك` | `langmiddle.memory.facts_manager.break_query_into_atomic` | دالة |
| `لانجميدل_ميموري_فاكتس_ماناجير_جلب_اكتيونس` | `langmiddle.memory.facts_manager.get_actions` | دالة |
| `لانجميدل_ميموري_فاكتس_ماناجير_جينيرات_فاكت_كويس` | `langmiddle.memory.facts_manager.generate_fact_cues` | دالة |
| `لانجميدل_ميموري_فاكتس_ماناجير_فورماتيد_فاكتس` | `langmiddle.memory.facts_manager.formatted_facts` | دالة |
| `لانجميدل_ميموري_فاكتس_ماناجير_كويري_يكسيستينج_فاكتس` | `langmiddle.memory.facts_manager.query_existing_facts` | دالة |
| `لانجميدل_ميموري_فاكتس_ماناجير_ميساجيس_سوماري` | `langmiddle.memory.facts_manager.messages_summary` | دالة |
| `لانجميدل_ميموري_فاكتس_ماناجير_يكستراكت_فاكتس` | `langmiddle.memory.facts_manager.extract_facts` | دالة |
| `لانجميدل_ميموري_فاكتس_موديلس_اتوميك_كويريس` | `langmiddle.memory.facts_models.AtomicQueries` | دالة |
| `لانجميدل_ميموري_فاكتس_موديلس_اكتيون_عنصر` | `langmiddle.memory.facts_models.ActionItem` | دالة |
| `لانجميدل_ميموري_فاكتس_موديلس_فاكت_عنصر` | `langmiddle.memory.facts_models.FactItem` | دالة |
| `لانجميدل_ميموري_فاكتس_موديلس_فاكتس_اكتيونس` | `langmiddle.memory.facts_models.FactsActions` | دالة |
| `لانجميدل_ميموري_فاكتس_موديلس_كورينت_عنصر` | `langmiddle.memory.facts_models.CurrentItem` | دالة |
| `لانجميدل_ميموري_فاكتس_موديلس_كورينت_فاكتس` | `langmiddle.memory.facts_models.CurrentFacts` | دالة |
| `لانجميدل_ميموري_فاكتس_موديلس_كويس_ريسبونس` | `langmiddle.memory.facts_models.CuesResponse` | دالة |
| `لانجميدل_ميموري_فاكتس_موديلس_ميساجيس_سوماري` | `langmiddle.memory.facts_models.MessagesSummary` | دالة |
| `لانجميدل_ميموري_فاكتس_موديلس_يكستراكتيد_فاكتس` | `langmiddle.memory.facts_models.ExtractedFacts` | دالة |
| `لانجميدل_وتيلس_تسجيل_JSON_فورماتير` | `langmiddle.utils.logging.JSONFormatter` | دالة |
| `لانجميدل_وتيلس_تسجيل_JSON_فورماتير_فورمات` | `langmiddle.utils.logging.JSONFormatter.format` | دالة |
| `لانجميدل_وتيلس_تسجيل_جلب_جراف_لوجير` | `langmiddle.utils.logging.get_graph_logger` | دالة |
| `لانجميدل_وتيلس_تسجيل_جلب_ينفيرونمينت` | `langmiddle.utils.logging.get_environment` | دالة |
| `لانجميدل_وتيلس_تسجيل_خطأ` | `langmiddle.utils.logging.error` | دالة |
| `لانجميدل_وتيلس_تسجيل_ديبوج` | `langmiddle.utils.logging.debug` | دالة |
| `لانجميدل_وتيلس_تسجيل_سجل_كابتورينج_هاندلير` | `langmiddle.utils.logging.LogCapturingHandler` | دالة |
| `لانجميدل_وتيلس_تسجيل_سجل_كابتورينج_هاندلير_امسح_ميساجيس` | `langmiddle.utils.logging.LogCapturingHandler.clear_messages` | دالة |
| `لانجميدل_وتيلس_تسجيل_سجل_كابتورينج_هاندلير_جلب_ميساجيس` | `langmiddle.utils.logging.LogCapturingHandler.get_messages` | دالة |
| `لانجميدل_وتيلس_تسجيل_سجل_كابتورينج_هاندلير_يميت` | `langmiddle.utils.logging.LogCapturingHandler.emit` | دالة |
| `لانجميدل_وتيلس_تسجيل_سيتوب_لوجير` | `langmiddle.utils.logging.setup_logger` | دالة |
| `لانجميدل_وتيلس_تسجيل_كريتيكال` | `langmiddle.utils.logging.critical` | دالة |
| `لانجميدل_وتيلس_تسجيل_كولوريد_فورماتير` | `langmiddle.utils.logging.ColoredFormatter` | دالة |
| `لانجميدل_وتيلس_تسجيل_كولوريد_فورماتير_فورمات` | `langmiddle.utils.logging.ColoredFormatter.format` | دالة |
| `لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور` | `langmiddle.utils.logging.LoggerWithCapture` | دالة |
| `لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_امسح_ميساجيس` | `langmiddle.utils.logging.LoggerWithCapture.clear_messages` | دالة |
| `لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_جلب_كل_ميساجيس` | `langmiddle.utils.logging.LoggerWithCapture.get_all_messages` | دالة |
| `لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_خطأ` | `langmiddle.utils.logging.LoggerWithCapture.error` | دالة |
| `لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_ديبوج` | `langmiddle.utils.logging.LoggerWithCapture.debug` | دالة |
| `لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_كريتيكال` | `langmiddle.utils.logging.LoggerWithCapture.critical` | دالة |
| `لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_معلومات` | `langmiddle.utils.logging.LoggerWithCapture.info` | دالة |
| `لانجميدل_وتيلس_تسجيل_لوجير_ويث_كابتور_وارنينج` | `langmiddle.utils.logging.LoggerWithCapture.warning` | دالة |
| `لانجميدل_وتيلس_تسجيل_معلومات` | `langmiddle.utils.logging.info` | دالة |
| `لانجميدل_وتيلس_تسجيل_هل_برودوكتيون` | `langmiddle.utils.logging.is_production` | دالة |
| `لانجميدل_وتيلس_تسجيل_وارنينج` | `langmiddle.utils.logging.warning` | دالة |
| `لانجميدل_وتيلس_رونتيم_اوث_ستوراج` | `langmiddle.utils.runtime.auth_storage` | دالة |
| `لانجميدل_وتيلس_رونتيم_جلب_وسير_يد` | `langmiddle.utils.runtime.get_user_id` | دالة |
| `لانجميدل_وتيلس_ميساجيس_صفّي_تول_ميساجيس` | `langmiddle.utils.messages.filter_tool_messages` | دالة |
| `لانجميدل_وتيلس_ميساجيس_قسّم_ميساجيس` | `langmiddle.utils.messages.split_messages` | دالة |
| `لانجميدل_وتيلس_ميساجيس_ميساج_نص_كونتينتس` | `langmiddle.utils.messages.message_string_contents` | دالة |
| `لانجميدل_وتيلس_ميساجيس_هل_تول_ميساج` | `langmiddle.utils.messages.is_tool_message` | دالة |
| `لانجميدل_وتيلس_ميساجيس_يمبيد_ميساجيس` | `langmiddle.utils.messages.embed_messages` | دالة |
| `لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_BASIC_INFO_ينجيكتور` | `langmiddle.memory.facts_prompts.DEFAULT_BASIC_INFO_INJECTOR` | ثابت |
| `لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_CUES_برودوسير` | `langmiddle.memory.facts_prompts.DEFAULT_CUES_PRODUCER` | ثابت |
| `لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_FACTS_وبداتير` | `langmiddle.memory.facts_prompts.DEFAULT_FACTS_UPDATER` | ثابت |
| `لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_FACTS_يكستراكتور` | `langmiddle.memory.facts_prompts.DEFAULT_FACTS_EXTRACTOR` | ثابت |
| `لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_FACTS_ينجيكتور` | `langmiddle.memory.facts_prompts.DEFAULT_FACTS_INJECTOR` | ثابت |
| `لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_PREV_سوماري` | `langmiddle.memory.facts_prompts.DEFAULT_PREV_SUMMARY` | ثابت |
| `لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_QUERY_بريكير` | `langmiddle.memory.facts_prompts.DEFAULT_QUERY_BREAKER` | ثابت |
| `لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_SMITH_وبداتير` | `langmiddle.memory.facts_prompts.DEFAULT_SMITH_UPDATER` | ثابت |
| `لانجميدل_ميموري_فاكتس_برومبتس_افتراضي_SMITH_يكستراكتور` | `langmiddle.memory.facts_prompts.DEFAULT_SMITH_EXTRACTOR` | ثابت |
| `لانجميدل_ميموري_فاكتس_ماناجير_TYPE_تشيكينج` | `langmiddle.memory.facts_manager.TYPE_CHECKING` | ثابت |
| `لانجميدل_ميموري_فاكتس_ماناجير_افتراضي_CUES_برودوسير` | `langmiddle.memory.facts_manager.DEFAULT_CUES_PRODUCER` | ثابت |
| `لانجميدل_ميموري_فاكتس_ماناجير_افتراضي_FACTS_وبداتير` | `langmiddle.memory.facts_manager.DEFAULT_FACTS_UPDATER` | ثابت |
| `لانجميدل_ميموري_فاكتس_ماناجير_افتراضي_FACTS_يكستراكتور` | `langmiddle.memory.facts_manager.DEFAULT_FACTS_EXTRACTOR` | ثابت |
| `لانجميدل_ميموري_فاكتس_ماناجير_افتراضي_PREV_سوماري` | `langmiddle.memory.facts_manager.DEFAULT_PREV_SUMMARY` | ثابت |
| `لانجميدل_ميموري_فاكتس_ماناجير_افتراضي_QUERY_بريكير` | `langmiddle.memory.facts_manager.DEFAULT_QUERY_BREAKER` | ثابت |
| `لانجميدل_ميموري_فاكتس_ماناجير_افتراضي_سوماري_برومبت` | `langmiddle.memory.facts_manager.DEFAULT_SUMMARY_PROMPT` | ثابت |
| `لانجميدل_وتيلس_رونتيم_TYPE_تشيكينج` | `langmiddle.utils.runtime.TYPE_CHECKING` | ثابت |
