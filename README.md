Last updated: 2026-12-08

# مكتبة tyba_client للغة APL

مكتبة tyba_client للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tyba_client`.

## التثبيت

```
عمار مكتبة تحميل tyba_client
```

أو من داخل مشروعك:

```apl
استورد tyba_client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tyba_client`، فلازم تكون متسطبة:

```
pip install tyba-client
```

## الكلمات اللي بتضيفها

**104 عنصراً عربياً** (الدوال: 71، الثوابت: 33).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيبا_كلينت_فوريكاست_ضرب` | `tyba_client.forecast.Product` | دالة |
| `تيبا_كلينت_فوريكاست_فوريكاست` | `tyba_client.forecast.Forecast` | دالة |
| `تيبا_كلينت_فوريكاست_فوريكاست_اكتوالس` | `tyba_client.forecast.Forecast.actuals` | دالة |
| `تيبا_كلينت_فوريكاست_فوريكاست_جلب` | `tyba_client.forecast.Forecast.get` | دالة |
| `تيبا_كلينت_فوريكاست_فوريكاست_حسب_فينتاج` | `tyba_client.forecast.Forecast.by_vintage` | دالة |
| `تيبا_كلينت_فوريكاست_فوريكاست_حسب_فينتاج_بروبابيليستيك` | `tyba_client.forecast.Forecast.by_vintage_probabilistic` | دالة |
| `تيبا_كلينت_فوريكاست_فوريكاست_فينتاجيد` | `tyba_client.forecast.Forecast.vintaged` | دالة |
| `تيبا_كلينت_فوريكاست_فوريكاست_فينتاجيد_بروبابيليستيك` | `tyba_client.forecast.Forecast.vintaged_probabilistic` | دالة |
| `تيبا_كلينت_فوريكاست_فوريكاست_فينتاجيد_حسب_وبيراتينج_تاريخ` | `tyba_client.forecast.Forecast.vintaged_by_operating_date` | دالة |
| `تيبا_كلينت_فوريكاست_فوريكاست_موست_ريسينت` | `tyba_client.forecast.Forecast.most_recent` | دالة |
| `تيبا_كلينت_فوريكاست_فوريكاست_موست_ريسينت_بروبابيليستيك` | `tyba_client.forecast.Forecast.most_recent_probabilistic` | دالة |
| `تيبا_كلينت_فوريكاست_فوريكاست_موست_ريسينت_حسب_وبيراتينج_تاريخ` | `tyba_client.forecast.Forecast.most_recent_by_operating_date` | دالة |
| `تيبا_كلينت_كلينت_LMP` | `tyba_client.client.LMP` | دالة |
| `تيبا_كلينت_كلينت_LMP_بوست` | `tyba_client.client.LMP.post` | دالة |
| `تيبا_كلينت_كلينت_LMP_جلب` | `tyba_client.client.LMP.get` | دالة |
| `تيبا_كلينت_كلينت_LMP_جلب_بريسيس` | `tyba_client.client.LMP.get_prices` | دالة |
| `تيبا_كلينت_كلينت_LMP_جلب_كل_نوديس` | `tyba_client.client.LMP.get_all_nodes` | دالة |
| `تيبا_كلينت_كلينت_LMP_سيرتش_نوديس` | `tyba_client.client.LMP.search_nodes` | دالة |
| `تيبا_كلينت_كلينت_انسيلاري` | `tyba_client.client.Ancillary` | دالة |
| `تيبا_كلينت_كلينت_انسيلاري_جلب` | `tyba_client.client.Ancillary.get` | دالة |
| `تيبا_كلينت_كلينت_انسيلاري_جلب_بريسيس` | `tyba_client.client.Ancillary.get_prices` | دالة |
| `تيبا_كلينت_كلينت_انسيلاري_جلب_بريسينج_ريجيونس` | `tyba_client.client.Ancillary.get_pricing_regions` | دالة |
| `تيبا_كلينت_كلينت_انسيلاري_ريجيون_بيانات` | `tyba_client.client.AncillaryRegionData` | دالة |
| `تيبا_كلينت_كلينت_انسيلاري_سيرفيك` | `tyba_client.client.AncillaryService` | دالة |
| `تيبا_كلينت_كلينت_بارس_ف_1_نتيجة` | `tyba_client.client.parse_v1_result` | دالة |
| `تيبا_كلينت_كلينت_بريك_وقت_سيريس` | `tyba_client.client.PriceTimeSeries` | دالة |
| `تيبا_كلينت_كلينت_سيرفيسيس` | `tyba_client.client.Services` | دالة |
| `تيبا_كلينت_كلينت_سيرفيسيس_بوست` | `tyba_client.client.Services.post` | دالة |
| `تيبا_كلينت_كلينت_سيرفيسيس_جلب` | `tyba_client.client.Services.get` | دالة |
| `تيبا_كلينت_كلينت_سيرفيسيس_جلب_كل_يسوس` | `tyba_client.client.Services.get_all_isos` | دالة |
| `تيبا_كلينت_كلينت_كلينت` | `tyba_client.client.Client` | دالة |
| `تيبا_كلينت_كلينت_كلينت_انتظار_عند_نتيجة` | `tyba_client.client.Client.wait_on_result` | دالة |
| `تيبا_كلينت_كلينت_كلينت_بوست` | `tyba_client.client.Client.post` | دالة |
| `تيبا_كلينت_كلينت_كلينت_جلب` | `tyba_client.client.Client.get` | دالة |
| `تيبا_كلينت_كلينت_كلينت_جلب_ستاتوس` | `tyba_client.client.Client.get_status` | دالة |
| `تيبا_كلينت_كلينت_كلينت_ستشيدول` | `tyba_client.client.Client.schedule` | دالة |
| `تيبا_كلينت_كلينت_كلينت_ستشيدول_بف` | `tyba_client.client.Client.schedule_pv` | دالة |
| `تيبا_كلينت_كلينت_كلينت_ستشيدول_بف_ستوراج` | `tyba_client.client.Client.schedule_pv_storage` | دالة |
| `تيبا_كلينت_كلينت_كلينت_ستشيدول_ستوراج` | `tyba_client.client.Client.schedule_storage` | دالة |
| `تيبا_كلينت_كلينت_ماركيت` | `tyba_client.client.Market` | دالة |
| `تيبا_كلينت_كلينت_موديل_ستاتوس` | `tyba_client.client.ModelStatus` | دالة |
| `تيبا_كلينت_كلينت_نود_بيانات` | `tyba_client.client.NodeData` | دالة |
| `تيبا_كلينت_كلينت_نود_سيرتش_بيانات` | `tyba_client.client.NodeSearchData` | دالة |
| `تيبا_كلينت_كلينت_نود_نوع` | `tyba_client.client.NodeType` | دالة |
| `تيبا_كلينت_كلينت_ونكنون_شغّل_يد` | `tyba_client.client.UnknownRunId` | دالة |
| `تيبا_كلينت_وبيراتيونس_فاليداتيون_خطأ` | `tyba_client.operations.ValidationError` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس` | `tyba_client.operations.Operations` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_API_خطأ` | `tyba_client.operations.OperationsAPIError` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_اسيت` | `tyba_client.operations.Operations.asset` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_اسيت_دوكومينتس` | `tyba_client.operations.Operations.asset_documents` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_اسيت_ديتيلس` | `tyba_client.operations.Operations.asset_details` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_اسيت_سيتينجس` | `tyba_client.operations.Operations.asset_settings` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_اسيتس` | `tyba_client.operations.Operations.assets` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_انتظار_فور_دا_ريرون` | `tyba_client.operations.Operations.wait_for_da_rerun` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_اوتاجيس` | `tyba_client.operations.Operations.outages` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_بوست` | `tyba_client.operations.Operations.post` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_بيرفورمانك_ريبورت` | `tyba_client.operations.Operations.performance_report` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_تيليميتري` | `tyba_client.operations.Operations.telemetry` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_جلب` | `tyba_client.operations.Operations.get` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_جلب_دا_ريرون` | `tyba_client.operations.Operations.get_da_rerun` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_دا_سنابشوت` | `tyba_client.operations.Operations.da_snapshot` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_ريكويست_دا_ريرون` | `tyba_client.operations.Operations.request_da_rerun` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_ضبط_اسيت_وفيريديس` | `tyba_client.operations.Operations.set_asset_overrides` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_هيستوري` | `tyba_client.operations.Operations.history` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_ورج_سيتينجس` | `tyba_client.operations.Operations.org_settings` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_ورجس` | `tyba_client.operations.Operations.orgs` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_وفيريديس_ستشيما` | `tyba_client.operations.Operations.overrides_schema` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_يديت_اسيت` | `tyba_client.operations.Operations.edit_asset` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_يديت_اسيت_سيتينجس` | `tyba_client.operations.Operations.edit_asset_settings` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_يديت_اسيتس` | `tyba_client.operations.Operations.edit_assets` | دالة |
| `تيبا_كلينت_وبيراتيونس_وبيراتيونس_يديت_ورج_سيتينجس` | `tyba_client.operations.Operations.edit_org_settings` | دالة |
| `تيبا_كلينت_فوريكاست_ضرب_DA` | `tyba_client.forecast.Product.DA` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_DA_ينيرجي_GT_RT_ينيرجي_بروبابيليتي` | `tyba_client.forecast.Product.DA_ENERGY_GT_RT_ENERGY_PROBABILITY` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_ECRS` | `tyba_client.forecast.Product.ECRS` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_IR_DOWN` | `tyba_client.forecast.Product.IR_DOWN` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_IR_UP` | `tyba_client.forecast.Product.IR_UP` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_LOAD` | `tyba_client.forecast.Product.LOAD` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_NON_SPIN_ريسيرفيس` | `tyba_client.forecast.Product.NON_SPIN_RESERVES` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_RC_DOWN` | `tyba_client.forecast.Product.RC_DOWN` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_RC_UP` | `tyba_client.forecast.Product.RC_UP` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_REG_DOWN` | `tyba_client.forecast.Product.REG_DOWN` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_REG_UP` | `tyba_client.forecast.Product.REG_UP` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_RT_ECRS` | `tyba_client.forecast.Product.RT_ECRS` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_RT_LMP` | `tyba_client.forecast.Product.RT_LMP` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_RT_NON_SPIN_ريسيرفيس` | `tyba_client.forecast.Product.RT_NON_SPIN_RESERVES` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_RT_REG_DOWN` | `tyba_client.forecast.Product.RT_REG_DOWN` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_RT_REG_UP` | `tyba_client.forecast.Product.RT_REG_UP` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_RT_ريسيرفيس` | `tyba_client.forecast.Product.RT_RESERVES` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_RT_ينيرجي_GT_DA_ينيرجي_بروبابيليتي` | `tyba_client.forecast.Product.RT_ENERGY_GT_DA_ENERGY_PROBABILITY` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_ريجولاتيون` | `tyba_client.forecast.Product.REGULATION` | ثابت |
| `تيبا_كلينت_فوريكاست_ضرب_ريسيرفيس` | `tyba_client.forecast.Product.RESERVES` | ثابت |
| `تيبا_كلينت_كلينت_انسيلاري_سيرفيك_ECRS` | `tyba_client.client.AncillaryService.ECRS` | ثابت |
| `تيبا_كلينت_كلينت_انسيلاري_سيرفيك_ريجولاتيون_DOWN` | `tyba_client.client.AncillaryService.REGULATION_DOWN` | ثابت |
| `تيبا_كلينت_كلينت_انسيلاري_سيرفيك_ريجولاتيون_UP` | `tyba_client.client.AncillaryService.REGULATION_UP` | ثابت |
| `تيبا_كلينت_كلينت_انسيلاري_سيرفيك_ريسيرفيس` | `tyba_client.client.AncillaryService.RESERVES` | ثابت |
| `تيبا_كلينت_كلينت_ماركيت_DA` | `tyba_client.client.Market.DA` | ثابت |
| `تيبا_كلينت_كلينت_ماركيت_RT` | `tyba_client.client.Market.RT` | ثابت |
| `تيبا_كلينت_كلينت_نود_نوع_HUB` | `tyba_client.client.NodeType.HUB` | ثابت |
| `تيبا_كلينت_كلينت_نود_نوع_LOAD` | `tyba_client.client.NodeType.LOAD` | ثابت |
| `تيبا_كلينت_كلينت_نود_نوع_NA` | `tyba_client.client.NodeType.NA` | ثابت |
| `تيبا_كلينت_كلينت_نود_نوع_SPTIE` | `tyba_client.client.NodeType.SPTIE` | ثابت |
| `تيبا_كلينت_كلينت_نود_نوع_اجريجات` | `tyba_client.client.NodeType.AGGREGATE` | ثابت |
| `تيبا_كلينت_كلينت_نود_نوع_جينيراتور` | `tyba_client.client.NodeType.GENERATOR` | ثابت |
| `تيبا_كلينت_كلينت_نود_نوع_ينتيرتي` | `tyba_client.client.NodeType.INTERTIE` | ثابت |
