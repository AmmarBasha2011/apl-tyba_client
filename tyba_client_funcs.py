"""مولّد تلقائياً — مكتبة tyba_client لـ APL.

مكتبة tyba_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tyba_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TYBA_CLIENT_FUNCS = {
    "تيبا_كلينت_فوريكاست_ضرب": "tyba_client.forecast.Product",
    "تيبا_كلينت_فوريكاست_فوريكاست": "tyba_client.forecast.Forecast",
    "تيبا_كلينت_فوريكاست_فوريكاست_اكتوالس": "tyba_client.forecast.Forecast.actuals",
    "تيبا_كلينت_فوريكاست_فوريكاست_جلب": "tyba_client.forecast.Forecast.get",
    "تيبا_كلينت_فوريكاست_فوريكاست_حسب_فينتاج": "tyba_client.forecast.Forecast.by_vintage",
    "تيبا_كلينت_فوريكاست_فوريكاست_حسب_فينتاج_بروبابيليستيك": "tyba_client.forecast.Forecast.by_vintage_probabilistic",
    "تيبا_كلينت_فوريكاست_فوريكاست_فينتاجيد": "tyba_client.forecast.Forecast.vintaged",
    "تيبا_كلينت_فوريكاست_فوريكاست_فينتاجيد_بروبابيليستيك": "tyba_client.forecast.Forecast.vintaged_probabilistic",
    "تيبا_كلينت_فوريكاست_فوريكاست_فينتاجيد_حسب_وبيراتينج_تاريخ": "tyba_client.forecast.Forecast.vintaged_by_operating_date",
    "تيبا_كلينت_فوريكاست_فوريكاست_موست_ريسينت": "tyba_client.forecast.Forecast.most_recent",
    "تيبا_كلينت_فوريكاست_فوريكاست_موست_ريسينت_بروبابيليستيك": "tyba_client.forecast.Forecast.most_recent_probabilistic",
    "تيبا_كلينت_فوريكاست_فوريكاست_موست_ريسينت_حسب_وبيراتينج_تاريخ": "tyba_client.forecast.Forecast.most_recent_by_operating_date",
    "تيبا_كلينت_كلينت_LMP": "tyba_client.client.LMP",
    "تيبا_كلينت_كلينت_LMP_بوست": "tyba_client.client.LMP.post",
    "تيبا_كلينت_كلينت_LMP_جلب": "tyba_client.client.LMP.get",
    "تيبا_كلينت_كلينت_LMP_جلب_بريسيس": "tyba_client.client.LMP.get_prices",
    "تيبا_كلينت_كلينت_LMP_جلب_كل_نوديس": "tyba_client.client.LMP.get_all_nodes",
    "تيبا_كلينت_كلينت_LMP_سيرتش_نوديس": "tyba_client.client.LMP.search_nodes",
    "تيبا_كلينت_كلينت_انسيلاري": "tyba_client.client.Ancillary",
    "تيبا_كلينت_كلينت_انسيلاري_جلب": "tyba_client.client.Ancillary.get",
    "تيبا_كلينت_كلينت_انسيلاري_جلب_بريسيس": "tyba_client.client.Ancillary.get_prices",
    "تيبا_كلينت_كلينت_انسيلاري_جلب_بريسينج_ريجيونس": "tyba_client.client.Ancillary.get_pricing_regions",
    "تيبا_كلينت_كلينت_انسيلاري_ريجيون_بيانات": "tyba_client.client.AncillaryRegionData",
    "تيبا_كلينت_كلينت_انسيلاري_سيرفيك": "tyba_client.client.AncillaryService",
    "تيبا_كلينت_كلينت_بارس_ف_1_نتيجة": "tyba_client.client.parse_v1_result",
    "تيبا_كلينت_كلينت_بريك_وقت_سيريس": "tyba_client.client.PriceTimeSeries",
    "تيبا_كلينت_كلينت_سيرفيسيس": "tyba_client.client.Services",
    "تيبا_كلينت_كلينت_سيرفيسيس_بوست": "tyba_client.client.Services.post",
    "تيبا_كلينت_كلينت_سيرفيسيس_جلب": "tyba_client.client.Services.get",
    "تيبا_كلينت_كلينت_سيرفيسيس_جلب_كل_يسوس": "tyba_client.client.Services.get_all_isos",
    "تيبا_كلينت_كلينت_كلينت": "tyba_client.client.Client",
    "تيبا_كلينت_كلينت_كلينت_انتظار_عند_نتيجة": "tyba_client.client.Client.wait_on_result",
    "تيبا_كلينت_كلينت_كلينت_بوست": "tyba_client.client.Client.post",
    "تيبا_كلينت_كلينت_كلينت_جلب": "tyba_client.client.Client.get",
    "تيبا_كلينت_كلينت_كلينت_جلب_ستاتوس": "tyba_client.client.Client.get_status",
    "تيبا_كلينت_كلينت_كلينت_ستشيدول": "tyba_client.client.Client.schedule",
    "تيبا_كلينت_كلينت_كلينت_ستشيدول_بف": "tyba_client.client.Client.schedule_pv",
    "تيبا_كلينت_كلينت_كلينت_ستشيدول_بف_ستوراج": "tyba_client.client.Client.schedule_pv_storage",
    "تيبا_كلينت_كلينت_كلينت_ستشيدول_ستوراج": "tyba_client.client.Client.schedule_storage",
    "تيبا_كلينت_كلينت_ماركيت": "tyba_client.client.Market",
    "تيبا_كلينت_كلينت_موديل_ستاتوس": "tyba_client.client.ModelStatus",
    "تيبا_كلينت_كلينت_نود_بيانات": "tyba_client.client.NodeData",
    "تيبا_كلينت_كلينت_نود_سيرتش_بيانات": "tyba_client.client.NodeSearchData",
    "تيبا_كلينت_كلينت_نود_نوع": "tyba_client.client.NodeType",
    "تيبا_كلينت_كلينت_ونكنون_شغّل_يد": "tyba_client.client.UnknownRunId",
    "تيبا_كلينت_وبيراتيونس_فاليداتيون_خطأ": "tyba_client.operations.ValidationError",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس": "tyba_client.operations.Operations",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_API_خطأ": "tyba_client.operations.OperationsAPIError",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_اسيت": "tyba_client.operations.Operations.asset",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_اسيت_دوكومينتس": "tyba_client.operations.Operations.asset_documents",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_اسيت_ديتيلس": "tyba_client.operations.Operations.asset_details",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_اسيت_سيتينجس": "tyba_client.operations.Operations.asset_settings",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_اسيتس": "tyba_client.operations.Operations.assets",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_انتظار_فور_دا_ريرون": "tyba_client.operations.Operations.wait_for_da_rerun",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_اوتاجيس": "tyba_client.operations.Operations.outages",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_بوست": "tyba_client.operations.Operations.post",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_بيرفورمانك_ريبورت": "tyba_client.operations.Operations.performance_report",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_تيليميتري": "tyba_client.operations.Operations.telemetry",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_جلب": "tyba_client.operations.Operations.get",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_جلب_دا_ريرون": "tyba_client.operations.Operations.get_da_rerun",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_دا_سنابشوت": "tyba_client.operations.Operations.da_snapshot",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_ريكويست_دا_ريرون": "tyba_client.operations.Operations.request_da_rerun",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_ضبط_اسيت_وفيريديس": "tyba_client.operations.Operations.set_asset_overrides",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_هيستوري": "tyba_client.operations.Operations.history",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_ورج_سيتينجس": "tyba_client.operations.Operations.org_settings",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_ورجس": "tyba_client.operations.Operations.orgs",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_وفيريديس_ستشيما": "tyba_client.operations.Operations.overrides_schema",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_يديت_اسيت": "tyba_client.operations.Operations.edit_asset",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_يديت_اسيت_سيتينجس": "tyba_client.operations.Operations.edit_asset_settings",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_يديت_اسيتس": "tyba_client.operations.Operations.edit_assets",
    "تيبا_كلينت_وبيراتيونس_وبيراتيونس_يديت_ورج_سيتينجس": "tyba_client.operations.Operations.edit_org_settings",
}

TYBA_CLIENT_CONSTS = {
    "تيبا_كلينت_فوريكاست_ضرب_DA": "tyba_client.forecast.Product.DA",
    "تيبا_كلينت_فوريكاست_ضرب_DA_ينيرجي_GT_RT_ينيرجي_بروبابيليتي": "tyba_client.forecast.Product.DA_ENERGY_GT_RT_ENERGY_PROBABILITY",
    "تيبا_كلينت_فوريكاست_ضرب_ECRS": "tyba_client.forecast.Product.ECRS",
    "تيبا_كلينت_فوريكاست_ضرب_IR_DOWN": "tyba_client.forecast.Product.IR_DOWN",
    "تيبا_كلينت_فوريكاست_ضرب_IR_UP": "tyba_client.forecast.Product.IR_UP",
    "تيبا_كلينت_فوريكاست_ضرب_LOAD": "tyba_client.forecast.Product.LOAD",
    "تيبا_كلينت_فوريكاست_ضرب_NON_SPIN_ريسيرفيس": "tyba_client.forecast.Product.NON_SPIN_RESERVES",
    "تيبا_كلينت_فوريكاست_ضرب_RC_DOWN": "tyba_client.forecast.Product.RC_DOWN",
    "تيبا_كلينت_فوريكاست_ضرب_RC_UP": "tyba_client.forecast.Product.RC_UP",
    "تيبا_كلينت_فوريكاست_ضرب_REG_DOWN": "tyba_client.forecast.Product.REG_DOWN",
    "تيبا_كلينت_فوريكاست_ضرب_REG_UP": "tyba_client.forecast.Product.REG_UP",
    "تيبا_كلينت_فوريكاست_ضرب_RT_ECRS": "tyba_client.forecast.Product.RT_ECRS",
    "تيبا_كلينت_فوريكاست_ضرب_RT_LMP": "tyba_client.forecast.Product.RT_LMP",
    "تيبا_كلينت_فوريكاست_ضرب_RT_NON_SPIN_ريسيرفيس": "tyba_client.forecast.Product.RT_NON_SPIN_RESERVES",
    "تيبا_كلينت_فوريكاست_ضرب_RT_REG_DOWN": "tyba_client.forecast.Product.RT_REG_DOWN",
    "تيبا_كلينت_فوريكاست_ضرب_RT_REG_UP": "tyba_client.forecast.Product.RT_REG_UP",
    "تيبا_كلينت_فوريكاست_ضرب_RT_ريسيرفيس": "tyba_client.forecast.Product.RT_RESERVES",
    "تيبا_كلينت_فوريكاست_ضرب_RT_ينيرجي_GT_DA_ينيرجي_بروبابيليتي": "tyba_client.forecast.Product.RT_ENERGY_GT_DA_ENERGY_PROBABILITY",
    "تيبا_كلينت_فوريكاست_ضرب_ريجولاتيون": "tyba_client.forecast.Product.REGULATION",
    "تيبا_كلينت_فوريكاست_ضرب_ريسيرفيس": "tyba_client.forecast.Product.RESERVES",
    "تيبا_كلينت_كلينت_انسيلاري_سيرفيك_ECRS": "tyba_client.client.AncillaryService.ECRS",
    "تيبا_كلينت_كلينت_انسيلاري_سيرفيك_ريجولاتيون_DOWN": "tyba_client.client.AncillaryService.REGULATION_DOWN",
    "تيبا_كلينت_كلينت_انسيلاري_سيرفيك_ريجولاتيون_UP": "tyba_client.client.AncillaryService.REGULATION_UP",
    "تيبا_كلينت_كلينت_انسيلاري_سيرفيك_ريسيرفيس": "tyba_client.client.AncillaryService.RESERVES",
    "تيبا_كلينت_كلينت_ماركيت_DA": "tyba_client.client.Market.DA",
    "تيبا_كلينت_كلينت_ماركيت_RT": "tyba_client.client.Market.RT",
    "تيبا_كلينت_كلينت_نود_نوع_HUB": "tyba_client.client.NodeType.HUB",
    "تيبا_كلينت_كلينت_نود_نوع_LOAD": "tyba_client.client.NodeType.LOAD",
    "تيبا_كلينت_كلينت_نود_نوع_NA": "tyba_client.client.NodeType.NA",
    "تيبا_كلينت_كلينت_نود_نوع_SPTIE": "tyba_client.client.NodeType.SPTIE",
    "تيبا_كلينت_كلينت_نود_نوع_اجريجات": "tyba_client.client.NodeType.AGGREGATE",
    "تيبا_كلينت_كلينت_نود_نوع_جينيراتور": "tyba_client.client.NodeType.GENERATOR",
    "تيبا_كلينت_كلينت_نود_نوع_ينتيرتي": "tyba_client.client.NodeType.INTERTIE",
}

IMPORT_MODULES = ['tyba_client', 'tyba_client.client', 'tyba_client.forecast', 'tyba_client.operations']
IMPORT_CHECK = r"(?<![\w.])(?:tyba_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TYBA_CLIENT_HELP = [
    "# tyba_client - مكتبة tyba_client للغة APL",
]

_TYBA_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tyba_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TYBA_CLIENT_CONSTS:
        return TYBA_CLIENT_CONSTS[word]
    if word in TYBA_CLIENT_FUNCS:
        return TYBA_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TYBA_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TYBA_CLIENT_TOKEN.sub(_tyba_client_replace, text)
