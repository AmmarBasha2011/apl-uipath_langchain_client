"""مولّد تلقائياً — مكتبة uipath_langchain_client لـ APL.

مكتبة uipath_langchain_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية uipath_langchain_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UIPATH_LANGCHAIN_CLIENT_FUNCS = {
    "ويباث_لانجتشين_كلينت_أساس_كلينت_موديل_ديتيلس_فروم_موديل_معلومات": "uipath_langchain_client.base_client.model_details_from_model_info",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_LLM_كلينت": "uipath_langchain_client.base_client.UiPathBaseLLMClient",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_LLM_كلينت_سيتوب_موديل_معلومات": "uipath_langchain_client.base_client.UiPathBaseLLMClient.setup_model_info",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_LLM_كلينت_ويباث_اريكويست": "uipath_langchain_client.base_client.UiPathBaseLLMClient.uipath_arequest",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_LLM_كلينت_ويباث_استريم": "uipath_langchain_client.base_client.UiPathBaseLLMClient.uipath_astream",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_LLM_كلينت_ويباث_اسينك_كلينت": "uipath_langchain_client.base_client.UiPathBaseLLMClient.uipath_async_client",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_LLM_كلينت_ويباث_تدفق": "uipath_langchain_client.base_client.UiPathBaseLLMClient.uipath_stream",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_LLM_كلينت_ويباث_تزامن_كلينت": "uipath_langchain_client.base_client.UiPathBaseLLMClient.uipath_sync_client",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_LLM_كلينت_ويباث_ريكويست": "uipath_langchain_client.base_client.UiPathBaseLLMClient.uipath_request",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_تشات_موديل": "uipath_langchain_client.base_client.UiPathBaseChatModel",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_تشات_موديل_ابلي_موديل_سيتينجس": "uipath_langchain_client.base_client.UiPathBaseChatModel.apply_model_settings",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_تشات_موديل_اجينيرات": "uipath_langchain_client.base_client.UiPathBaseChatModel.agenerate",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_تشات_موديل_استريم": "uipath_langchain_client.base_client.UiPathBaseChatModel.astream",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_تشات_موديل_تدفق": "uipath_langchain_client.base_client.UiPathBaseChatModel.stream",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_تشات_موديل_جينيرات": "uipath_langchain_client.base_client.UiPathBaseChatModel.generate",
    "ويباث_لانجتشين_كلينت_أساس_كلينت_وي_مسار_أساس_يمبيدينجس": "uipath_langchain_client.base_client.UiPathBaseEmbeddings",
    "ويباث_لانجتشين_كلينت_تراسينج_سكيبس_كلينت_لم_سبان": "uipath_langchain_client.tracing.skips_client_llm_span",
    "ويباث_لانجتشين_كلينت_تراسينج_سكيبس_كلينت_لم_سبان_ين_كونتيكست": "uipath_langchain_client.tracing.skips_client_llm_span_in_context",
    "ويباث_لانجتشين_كلينت_تراسينج_لم_شغّل_بدء": "uipath_langchain_client.tracing.llm_run_start",
    "ويباث_لانجتشين_كلينت_فاكتوري_جلب_تشات_موديل": "uipath_langchain_client.factory.get_chat_model",
    "ويباث_لانجتشين_كلينت_فاكتوري_جلب_يمبيدينج_موديل": "uipath_langchain_client.factory.get_embedding_model",
    "ويباث_لانجتشين_كلينت_كالباكس_وي_مسار_ديناميك_هيديرس_رد_نداء": "uipath_langchain_client.callbacks.UiPathDynamicHeadersCallback",
    "ويباث_لانجتشين_كلينت_كالباكس_وي_مسار_ديناميك_هيديرس_رد_نداء_جلب_هيديرس": "uipath_langchain_client.callbacks.UiPathDynamicHeadersCallback.get_headers",
    "ويباث_لانجتشين_كلينت_كالباكس_وي_مسار_ديناميك_هيديرس_رد_نداء_عند_تشات_موديل_بدء": "uipath_langchain_client.callbacks.UiPathDynamicHeadersCallback.on_chat_model_start",
    "ويباث_لانجتشين_كلينت_كالباكس_وي_مسار_ديناميك_هيديرس_رد_نداء_عند_لم_بدء": "uipath_langchain_client.callbacks.UiPathDynamicHeadersCallback.on_llm_start",
    "ويباث_لانجتشين_كلينت_كالباكس_وي_مسار_ديناميك_هيديرس_رد_نداء_عند_لم_خطأ": "uipath_langchain_client.callbacks.UiPathDynamicHeadersCallback.on_llm_error",
    "ويباث_لانجتشين_كلينت_كالباكس_وي_مسار_ديناميك_هيديرس_رد_نداء_عند_لم_نهاية": "uipath_langchain_client.callbacks.UiPathDynamicHeadersCallback.on_llm_end",
    "ويباث_لانجتشين_كلينت_كلينتس_نورماليزيد_تشات_موديلس_وي_مسار_تشات": "uipath_langchain_client.clients.normalized.chat_models.UiPathChat",
    "ويباث_لانجتشين_كلينت_كلينتس_نورماليزيد_تشات_موديلس_وي_مسار_تشات_بيند_تولس": "uipath_langchain_client.clients.normalized.chat_models.UiPathChat.bind_tools",
    "ويباث_لانجتشين_كلينت_كلينتس_نورماليزيد_تشات_موديلس_وي_مسار_تشات_ويث_ستروكتوريد_اوتبوت": "uipath_langchain_client.clients.normalized.chat_models.UiPathChat.with_structured_output",
    "ويباث_لانجتشين_كلينت_كلينتس_نورماليزيد_يمبيدينجس_وي_مسار_يمبيدينجس": "uipath_langchain_client.clients.normalized.embeddings.UiPathEmbeddings",
    "ويباث_لانجتشين_كلينت_كلينتس_نورماليزيد_يمبيدينجس_وي_مسار_يمبيدينجس_ايمبيد_دوكومينتس": "uipath_langchain_client.clients.normalized.embeddings.UiPathEmbeddings.aembed_documents",
    "ويباث_لانجتشين_كلينت_كلينتس_نورماليزيد_يمبيدينجس_وي_مسار_يمبيدينجس_ايمبيد_كويري": "uipath_langchain_client.clients.normalized.embeddings.UiPathEmbeddings.aembed_query",
    "ويباث_لانجتشين_كلينت_كلينتس_نورماليزيد_يمبيدينجس_وي_مسار_يمبيدينجس_يمبيد_دوكومينتس": "uipath_langchain_client.clients.normalized.embeddings.UiPathEmbeddings.embed_documents",
    "ويباث_لانجتشين_كلينت_كلينتس_نورماليزيد_يمبيدينجس_وي_مسار_يمبيدينجس_يمبيد_كويري": "uipath_langchain_client.clients.normalized.embeddings.UiPathEmbeddings.embed_query",
}

UIPATH_LANGCHAIN_CLIENT_CONSTS = {
    "ويباث_لانجتشين_كلينت_تراسينج_ويباث_SKIP_كلينت_LLM_SPANS_KEY": "uipath_langchain_client.tracing.UIPATH_SKIP_CLIENT_LLM_SPANS_KEY",
    "ويباث_لانجتشين_كلينت_ويباث_SKIP_كلينت_LLM_SPANS_KEY": "uipath_langchain_client.UIPATH_SKIP_CLIENT_LLM_SPANS_KEY",
}

IMPORT_MODULES = ['uipath_langchain_client', 'uipath_langchain_client.base_client', 'uipath_langchain_client.callbacks', 'uipath_langchain_client.clients.normalized.chat_models', 'uipath_langchain_client.clients.normalized.embeddings', 'uipath_langchain_client.factory', 'uipath_langchain_client.tracing']
IMPORT_CHECK = r"(?<![\w.])(?:uipath_langchain_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UIPATH_LANGCHAIN_CLIENT_HELP = [
    "# uipath_langchain_client - مكتبة uipath_langchain_client للغة APL",
]

_UIPATH_LANGCHAIN_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uipath_langchain_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UIPATH_LANGCHAIN_CLIENT_CONSTS:
        return UIPATH_LANGCHAIN_CLIENT_CONSTS[word]
    if word in UIPATH_LANGCHAIN_CLIENT_FUNCS:
        return UIPATH_LANGCHAIN_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UIPATH_LANGCHAIN_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UIPATH_LANGCHAIN_CLIENT_TOKEN.sub(_uipath_langchain_client_replace, text)
