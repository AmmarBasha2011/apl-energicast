Last updated: 2026-12-28

# مكتبة energicast للغة APL

مكتبة energicast للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `energicast`.

## التثبيت

```
عمار مكتبة تحميل energicast
```

أو من داخل مشروعك:

```apl
استورد energicast
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `energicast`، فلازم تكون متسطبة:

```
pip install energicast
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 58، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_إعداد_اوتو_ML_إعداد` | `energicast.config.AutoMLConfig` | دالة |
| `مكتبة_إعداد_ترينينج_إعداد` | `energicast.config.TrainingConfig` | دالة |
| `مكتبة_إعداد_ترينينج_إعداد_تيميزون_معلومات` | `energicast.config.TrainingConfig.timezone_info` | دالة |
| `مكتبة_إعداد_داتاسيت_إعداد` | `energicast.config.DatasetConfig` | دالة |
| `مكتبة_إعداد_فاليداتيون_إعداد` | `energicast.config.ValidationConfig` | دالة |
| `مكتبة_إعداد_كوست_إعداد` | `energicast.config.CostConfig` | دالة |
| `مكتبة_اوتومل_سيرتش_اوتو_ML` | `energicast.automl.search.AutoML` | دالة |
| `مكتبة_اوتومل_سيرتش_اوتو_ML_فيت` | `energicast.automl.search.AutoML.fit` | دالة |
| `مكتبة_اوتومل_فاليداتيون_رولينج_نافذة` | `energicast.automl.validation.RollingWindow` | دالة |
| `مكتبة_اوتومل_فاليداتيون_رولينج_وريجين_إعداد` | `energicast.automl.validation.RollingOriginConfig` | دالة |
| `مكتبة_اوتومل_فاليداتيون_رولينج_وريجين_نوافذ` | `energicast.automl.validation.rolling_origin_windows` | دالة |
| `مكتبة_اوتومل_فاليداتيون_فاليداتيون_ريكوردس_فرام` | `energicast.automl.validation.validation_records_frame` | دالة |
| `مكتبة_باكتيست_باكتيست_نتيجة` | `energicast.backtest.BacktestResult` | دالة |
| `مكتبة_باكتيست_شغّل_باكتيست` | `energicast.backtest.run_backtest` | دالة |
| `مكتبة_بيانات_بف_سولار_بوسيتيون_فيتوريس` | `energicast.data.pv.solar_position_features` | دالة |
| `مكتبة_بيانات_ويثير_سيمبل_ويثير_فيتوريس` | `energicast.data.weather.simple_weather_features` | دالة |
| `مكتبة_بيانات_ينتسوي_حمّل_ينتسوي_عينة` | `energicast.data.entsoe.load_entsoe_sample` | دالة |
| `مكتبة_بيبيلين_بيبيلين_ارتيفاكتس` | `energicast.pipeline.PipelineArtifacts` | دالة |
| `مكتبة_بيبيلين_فوريكاست_بيبيلين` | `energicast.pipeline.ForecastPipeline` | دالة |
| `مكتبة_بيبيلين_فوريكاست_بيبيلين_بريديكت` | `energicast.pipeline.ForecastPipeline.predict` | دالة |
| `مكتبة_بيبيلين_فوريكاست_بيبيلين_حمّل` | `energicast.pipeline.ForecastPipeline.load` | دالة |
| `مكتبة_بيبيلين_فوريكاست_بيبيلين_ساف` | `energicast.pipeline.ForecastPipeline.save` | دالة |
| `مكتبة_بيبيلين_فوريكاست_بيبيلين_فيت` | `energicast.pipeline.ForecastPipeline.fit` | دالة |
| `مكتبة_بينتش_وبينستيف_حمّل_وبينستيف_ديمو` | `energicast.bench.openstef.load_openstef_demo` | دالة |
| `مكتبة_ديبلوي_يكسبورت_يكسبورت_بيبيلين` | `energicast.deploy.export.export_pipeline` | دالة |
| `مكتبة_سيناريوس_ويثير_ينسيمبل_نيف_ويثير_ينسيمبل` | `energicast.scenarios.weather_ensemble.naive_weather_ensemble` | دالة |
| `مكتبة_فيتوريس_ينيرجي_ماك_ينيرجي_فيتوريس` | `energicast.features.energy.make_energy_features` | دالة |
| `مكتبة_كلي_باكتيست` | `energicast.cli.backtest` | دالة |
| `مكتبة_كلي_ترين` | `energicast.cli.train` | دالة |
| `مكتبة_كلي_ريبورت` | `energicast.cli.report` | دالة |
| `مكتبة_كلي_يكسبورت` | `energicast.cli.export` | دالة |
| `مكتبة_موديلس_ريجيستري_ريجيستير_موديل` | `energicast.models.registry.register_model` | دالة |
| `مكتبة_موديلس_ريجيستري_فوريكاست_موديل` | `energicast.models.registry.ForecastModel` | دالة |
| `مكتبة_موديلس_ريجيستري_فوريكاست_موديل_بريديكت` | `energicast.models.registry.ForecastModel.predict` | دالة |
| `مكتبة_موديلس_ريجيستري_فوريكاست_موديل_حمّل` | `energicast.models.registry.ForecastModel.load` | دالة |
| `مكتبة_موديلس_ريجيستري_فوريكاست_موديل_ساف` | `energicast.models.registry.ForecastModel.save` | دالة |
| `مكتبة_موديلس_ريجيستري_فوريكاست_موديل_فيت` | `energicast.models.registry.ForecastModel.fit` | دالة |
| `مكتبة_موديلس_ريجيستري_موديل_ريجيستري` | `energicast.models.registry.ModelRegistry` | دالة |
| `مكتبة_موديلس_ريجيستري_موديل_ريجيستري_إنشاء` | `energicast.models.registry.ModelRegistry.create` | دالة |
| `مكتبة_موديلس_ريجيستري_موديل_ريجيستري_جلب` | `energicast.models.registry.ModelRegistry.get` | دالة |
| `مكتبة_موديلس_ريجيستري_موديل_ريجيستري_ريجيستير` | `energicast.models.registry.ModelRegistry.register` | دالة |
| `مكتبة_موديلس_ريجيستري_موديل_ريجيستري_ناميس` | `energicast.models.registry.ModelRegistry.names` | دالة |
| `مكتبة_موديلس_كسجب_XGB_فوريكاستير` | `energicast.models.xgb.XGBForecaster` | دالة |
| `مكتبة_موديلس_كسجب_XGB_فوريكاستير_بريديكت` | `energicast.models.xgb.XGBForecaster.predict` | دالة |
| `مكتبة_موديلس_كسجب_XGB_فوريكاستير_حمّل` | `energicast.models.xgb.XGBForecaster.load` | دالة |
| `مكتبة_موديلس_كسجب_XGB_فوريكاستير_ساف` | `energicast.models.xgb.XGBForecaster.save` | دالة |
| `مكتبة_موديلس_كسجب_XGB_فوريكاستير_فيت` | `energicast.models.xgb.XGBForecaster.fit` | دالة |
| `مكتبة_ميتريكس_ميتريكس_بينبال_لوس` | `energicast.metrics.metrics.pinball_loss` | دالة |
| `مكتبة_ميتريكس_ميتريكس_مولتي_كوانتيل_بينبال` | `energicast.metrics.metrics.multi_quantile_pinball` | دالة |
| `مكتبة_ميتريكس_ميتريكس_يمبالانك_كوست` | `energicast.metrics.metrics.imbalance_cost` | دالة |
| `مكتبة_ميتريكس_ميتريكس_يمبيريكال_كربس` | `energicast.metrics.metrics.empirical_crps` | دالة |
| `مكتبة_ميتريكس_ميتريكس_ينيرجي_ويغتيد_رمس` | `energicast.metrics.metrics.energy_weighted_rmse` | دالة |
| `مكتبة_هير_ريكونسيل_مينت_ريكونسيل` | `energicast.hier.reconcile.mint_reconcile` | دالة |
| `مكتبة_وتيلس_ينسور_فريق` | `energicast.utils.ensure_freq` | دالة |
| `مكتبة_يمبوت_سينث_جاب_فيلير` | `energicast.impute.synth.GapFiller` | دالة |
| `مكتبة_يمبوت_سينث_جاب_فيلير_ترانسفورم` | `energicast.impute.synth.GapFiller.transform` | دالة |
| `مكتبة_يمبوت_سينث_جاب_فيلير_فيت` | `energicast.impute.synth.GapFiller.fit` | دالة |
| `مكتبة_يمبوت_سينث_جاب_فيلير_فيت_ترانسفورم` | `energicast.impute.synth.GapFiller.fit_transform` | دالة |
