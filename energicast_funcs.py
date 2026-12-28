"""مولّد تلقائياً — مكتبة energicast لـ APL.

مكتبة energicast للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية energicast، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENERGICAST_FUNCS = {
    "مكتبة_إعداد_اوتو_ML_إعداد": "energicast.config.AutoMLConfig",
    "مكتبة_إعداد_ترينينج_إعداد": "energicast.config.TrainingConfig",
    "مكتبة_إعداد_ترينينج_إعداد_تيميزون_معلومات": "energicast.config.TrainingConfig.timezone_info",
    "مكتبة_إعداد_داتاسيت_إعداد": "energicast.config.DatasetConfig",
    "مكتبة_إعداد_فاليداتيون_إعداد": "energicast.config.ValidationConfig",
    "مكتبة_إعداد_كوست_إعداد": "energicast.config.CostConfig",
    "مكتبة_اوتومل_سيرتش_اوتو_ML": "energicast.automl.search.AutoML",
    "مكتبة_اوتومل_سيرتش_اوتو_ML_فيت": "energicast.automl.search.AutoML.fit",
    "مكتبة_اوتومل_فاليداتيون_رولينج_نافذة": "energicast.automl.validation.RollingWindow",
    "مكتبة_اوتومل_فاليداتيون_رولينج_وريجين_إعداد": "energicast.automl.validation.RollingOriginConfig",
    "مكتبة_اوتومل_فاليداتيون_رولينج_وريجين_نوافذ": "energicast.automl.validation.rolling_origin_windows",
    "مكتبة_اوتومل_فاليداتيون_فاليداتيون_ريكوردس_فرام": "energicast.automl.validation.validation_records_frame",
    "مكتبة_باكتيست_باكتيست_نتيجة": "energicast.backtest.BacktestResult",
    "مكتبة_باكتيست_شغّل_باكتيست": "energicast.backtest.run_backtest",
    "مكتبة_بيانات_بف_سولار_بوسيتيون_فيتوريس": "energicast.data.pv.solar_position_features",
    "مكتبة_بيانات_ويثير_سيمبل_ويثير_فيتوريس": "energicast.data.weather.simple_weather_features",
    "مكتبة_بيانات_ينتسوي_حمّل_ينتسوي_عينة": "energicast.data.entsoe.load_entsoe_sample",
    "مكتبة_بيبيلين_بيبيلين_ارتيفاكتس": "energicast.pipeline.PipelineArtifacts",
    "مكتبة_بيبيلين_فوريكاست_بيبيلين": "energicast.pipeline.ForecastPipeline",
    "مكتبة_بيبيلين_فوريكاست_بيبيلين_بريديكت": "energicast.pipeline.ForecastPipeline.predict",
    "مكتبة_بيبيلين_فوريكاست_بيبيلين_حمّل": "energicast.pipeline.ForecastPipeline.load",
    "مكتبة_بيبيلين_فوريكاست_بيبيلين_ساف": "energicast.pipeline.ForecastPipeline.save",
    "مكتبة_بيبيلين_فوريكاست_بيبيلين_فيت": "energicast.pipeline.ForecastPipeline.fit",
    "مكتبة_بينتش_وبينستيف_حمّل_وبينستيف_ديمو": "energicast.bench.openstef.load_openstef_demo",
    "مكتبة_ديبلوي_يكسبورت_يكسبورت_بيبيلين": "energicast.deploy.export.export_pipeline",
    "مكتبة_سيناريوس_ويثير_ينسيمبل_نيف_ويثير_ينسيمبل": "energicast.scenarios.weather_ensemble.naive_weather_ensemble",
    "مكتبة_فيتوريس_ينيرجي_ماك_ينيرجي_فيتوريس": "energicast.features.energy.make_energy_features",
    "مكتبة_كلي_باكتيست": "energicast.cli.backtest",
    "مكتبة_كلي_ترين": "energicast.cli.train",
    "مكتبة_كلي_ريبورت": "energicast.cli.report",
    "مكتبة_كلي_يكسبورت": "energicast.cli.export",
    "مكتبة_موديلس_ريجيستري_ريجيستير_موديل": "energicast.models.registry.register_model",
    "مكتبة_موديلس_ريجيستري_فوريكاست_موديل": "energicast.models.registry.ForecastModel",
    "مكتبة_موديلس_ريجيستري_فوريكاست_موديل_بريديكت": "energicast.models.registry.ForecastModel.predict",
    "مكتبة_موديلس_ريجيستري_فوريكاست_موديل_حمّل": "energicast.models.registry.ForecastModel.load",
    "مكتبة_موديلس_ريجيستري_فوريكاست_موديل_ساف": "energicast.models.registry.ForecastModel.save",
    "مكتبة_موديلس_ريجيستري_فوريكاست_موديل_فيت": "energicast.models.registry.ForecastModel.fit",
    "مكتبة_موديلس_ريجيستري_موديل_ريجيستري": "energicast.models.registry.ModelRegistry",
    "مكتبة_موديلس_ريجيستري_موديل_ريجيستري_إنشاء": "energicast.models.registry.ModelRegistry.create",
    "مكتبة_موديلس_ريجيستري_موديل_ريجيستري_جلب": "energicast.models.registry.ModelRegistry.get",
    "مكتبة_موديلس_ريجيستري_موديل_ريجيستري_ريجيستير": "energicast.models.registry.ModelRegistry.register",
    "مكتبة_موديلس_ريجيستري_موديل_ريجيستري_ناميس": "energicast.models.registry.ModelRegistry.names",
    "مكتبة_موديلس_كسجب_XGB_فوريكاستير": "energicast.models.xgb.XGBForecaster",
    "مكتبة_موديلس_كسجب_XGB_فوريكاستير_بريديكت": "energicast.models.xgb.XGBForecaster.predict",
    "مكتبة_موديلس_كسجب_XGB_فوريكاستير_حمّل": "energicast.models.xgb.XGBForecaster.load",
    "مكتبة_موديلس_كسجب_XGB_فوريكاستير_ساف": "energicast.models.xgb.XGBForecaster.save",
    "مكتبة_موديلس_كسجب_XGB_فوريكاستير_فيت": "energicast.models.xgb.XGBForecaster.fit",
    "مكتبة_ميتريكس_ميتريكس_بينبال_لوس": "energicast.metrics.metrics.pinball_loss",
    "مكتبة_ميتريكس_ميتريكس_مولتي_كوانتيل_بينبال": "energicast.metrics.metrics.multi_quantile_pinball",
    "مكتبة_ميتريكس_ميتريكس_يمبالانك_كوست": "energicast.metrics.metrics.imbalance_cost",
    "مكتبة_ميتريكس_ميتريكس_يمبيريكال_كربس": "energicast.metrics.metrics.empirical_crps",
    "مكتبة_ميتريكس_ميتريكس_ينيرجي_ويغتيد_رمس": "energicast.metrics.metrics.energy_weighted_rmse",
    "مكتبة_هير_ريكونسيل_مينت_ريكونسيل": "energicast.hier.reconcile.mint_reconcile",
    "مكتبة_وتيلس_ينسور_فريق": "energicast.utils.ensure_freq",
    "مكتبة_يمبوت_سينث_جاب_فيلير": "energicast.impute.synth.GapFiller",
    "مكتبة_يمبوت_سينث_جاب_فيلير_ترانسفورم": "energicast.impute.synth.GapFiller.transform",
    "مكتبة_يمبوت_سينث_جاب_فيلير_فيت": "energicast.impute.synth.GapFiller.fit",
    "مكتبة_يمبوت_سينث_جاب_فيلير_فيت_ترانسفورم": "energicast.impute.synth.GapFiller.fit_transform",
}

ENERGICAST_CONSTS = {
}

IMPORT_MODULES = ['energicast', 'energicast.automl.search', 'energicast.automl.validation', 'energicast.backtest', 'energicast.bench.openstef', 'energicast.cli', 'energicast.config', 'energicast.data.entsoe', 'energicast.data.pv', 'energicast.data.weather', 'energicast.deploy.export', 'energicast.features.energy', 'energicast.hier.reconcile', 'energicast.impute.synth', 'energicast.metrics.metrics', 'energicast.models.registry', 'energicast.models.xgb', 'energicast.pipeline', 'energicast.scenarios.weather_ensemble', 'energicast.utils']
IMPORT_CHECK = r"(?<![\w.])(?:energicast)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENERGICAST_HELP = [
    "# energicast - مكتبة energicast للغة APL",
]

_ENERGICAST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _energicast_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENERGICAST_CONSTS:
        return ENERGICAST_CONSTS[word]
    if word in ENERGICAST_FUNCS:
        return ENERGICAST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENERGICAST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENERGICAST_TOKEN.sub(_energicast_replace, text)
