"""مولّد تلقائياً — مكتبة datapackage لـ APL.

مكتبة datapackage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datapackage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATAPACKAGE_FUNCS = {
    "داتاباكاج_باكاج_باكاج": "datapackage.package.Package",
    "داتاباكاج_باكاج_باكاج_أضف_ريساورك": "datapackage.package.Package.add_resource",
    "داتاباكاج_باكاج_باكاج_إلى_جسون": "datapackage.package.Package.to_json",
    "داتاباكاج_باكاج_باكاج_إلى_قاموس": "datapackage.package.Package.to_dict",
    "داتاباكاج_باكاج_باكاج_احذف_ريساورك": "datapackage.package.Package.remove_resource",
    "داتاباكاج_باكاج_باكاج_تكرار_يرورس": "datapackage.package.Package.iter_errors",
    "داتاباكاج_باكاج_باكاج_جلب_جمّع": "datapackage.package.Package.get_group",
    "داتاباكاج_باكاج_باكاج_جلب_ريساورك": "datapackage.package.Package.get_resource",
    "داتاباكاج_باكاج_باكاج_ساف": "datapackage.package.Package.safe",
    "داتاباكاج_باكاج_باكاج_ساف_2": "datapackage.package.Package.save",
    "داتاباكاج_باكاج_باكاج_فاليدات": "datapackage.package.Package.validate",
    "داتاباكاج_باكاج_باكاج_كوميت": "datapackage.package.Package.commit",
    "داتاباكاج_باكاج_باكاج_ينفير": "datapackage.package.Package.infer",
    "داتاباكاج_بروفيل_بروفيل": "datapackage.profile.Profile",
    "داتاباكاج_بروفيل_بروفيل_إلى_قاموس": "datapackage.profile.Profile.to_dict",
    "داتاباكاج_بروفيل_بروفيل_تكرار_يرورس": "datapackage.profile.Profile.iter_errors",
    "داتاباكاج_بروفيل_بروفيل_فاليدات": "datapackage.profile.Profile.validate",
    "داتاباكاج_بوشبول_بوش_داتاباكاج": "datapackage.pushpull.push_datapackage",
    "داتاباكاج_بوشبول_بول_داتاباكاج": "datapackage.pushpull.pull_datapackage",
    "داتاباكاج_جمّع_جمّع": "datapackage.group.Group",
    "داتاباكاج_جمّع_جمّع_اقرأ": "datapackage.group.Group.read",
    "داتاباكاج_جمّع_جمّع_تشيك_ريلاتيونس": "datapackage.group.Group.check_relations",
    "داتاباكاج_جمّع_جمّع_تكرار": "datapackage.group.Group.iter",
    "داتاباكاج_ريجيستري_ريجيستري": "datapackage.registry.Registry",
    "داتاباكاج_ريجيستري_ريجيستري_جلب": "datapackage.registry.Registry.get",
    "داتاباكاج_ريساورك_ريساورك": "datapackage.resource.Resource",
    "داتاباكاج_ريساورك_ريساورك_أسقط_ريلاتيونس": "datapackage.resource.Resource.drop_relations",
    "داتاباكاج_ريساورك_ريساورك_اقرأ": "datapackage.resource.Resource.read",
    "داتاباكاج_ريساورك_ريساورك_تشيك_ريلاتيونس": "datapackage.resource.Resource.check_relations",
    "داتاباكاج_ريساورك_ريساورك_تشيك_ينتيجريتي": "datapackage.resource.Resource.check_integrity",
    "داتاباكاج_ريساورك_ريساورك_تكرار": "datapackage.resource.Resource.iter",
    "داتاباكاج_ريساورك_ريساورك_جلب_فوريجن_مفاتيح_قيم": "datapackage.resource.Resource.get_foreign_keys_values",
    "داتاباكاج_ريساورك_ريساورك_راو_اقرأ": "datapackage.resource.Resource.raw_read",
    "داتاباكاج_ريساورك_ريساورك_راو_تكرار": "datapackage.resource.Resource.raw_iter",
    "داتاباكاج_ريساورك_ريساورك_ساف": "datapackage.resource.Resource.save",
    "داتاباكاج_ريساورك_ريساورك_كوميت": "datapackage.resource.Resource.commit",
    "داتاباكاج_ريساورك_ريساورك_ينفير": "datapackage.resource.Resource.infer",
    "داتاباكاج_هيلبيرس_جلب_ديسكريبتور_أساس_مسار": "datapackage.helpers.get_descriptor_base_path",
    "داتاباكاج_هيلبيرس_ديريفيرينك_باكاج_ديسكريبتور": "datapackage.helpers.dereference_package_descriptor",
    "داتاباكاج_هيلبيرس_ديريفيرينك_ريساورك_ديسكريبتور": "datapackage.helpers.dereference_resource_descriptor",
    "داتاباكاج_هيلبيرس_ريتريف_ديسكريبتور": "datapackage.helpers.retrieve_descriptor",
    "داتاباكاج_هيلبيرس_هل_ساف_مسار": "datapackage.helpers.is_safe_path",
    "داتاباكاج_هيلبيرس_يكسباند_باكاج_ديسكريبتور": "datapackage.helpers.expand_package_descriptor",
    "داتاباكاج_هيلبيرس_يكسباند_ريساورك_ديسكريبتور": "datapackage.helpers.expand_resource_descriptor",
    "داتاباكاج_هيلبيرس_يكستراكت_شا_256_هاش": "datapackage.helpers.extract_sha256_hash",
    "داتاباكاج_هيلبيرس_ينسور_دير": "datapackage.helpers.ensure_dir",
    "داتاباكاج_يكسيبتيونس_بيانات_باكاج_استثناء": "datapackage.exceptions.DataPackageException",
    "داتاباكاج_يكسيبتيونس_تابل_ستشيما_استثناء": "datapackage.exceptions.TableSchemaException",
    "داتاباكاج_يكسيبتيونس_حمّل_خطأ": "datapackage.exceptions.LoadError",
    "داتاباكاج_يكسيبتيونس_ريجيستري_خطأ": "datapackage.exceptions.RegistryError",
    "داتاباكاج_يكسيبتيونس_ريلاتيون_خطأ": "datapackage.exceptions.RelationError",
    "داتاباكاج_يكسيبتيونس_ستشيما_خطأ": "datapackage.exceptions.SchemaError",
    "داتاباكاج_يكسيبتيونس_ستوراج_خطأ": "datapackage.exceptions.StorageError",
    "داتاباكاج_يكسيبتيونس_فاليداتيون_خطأ": "datapackage.exceptions.ValidationError",
    "داتاباكاج_يكسيبتيونس_كاست_خطأ": "datapackage.exceptions.CastError",
    "داتاباكاج_يكسيبتيونس_ينتيجريتي_خطأ": "datapackage.exceptions.IntegrityError",
}

DATAPACKAGE_CONSTS = {
    "داتاباكاج_إعداد_افتراضي_DATA_باكاج_بروفيل": "datapackage.config.DEFAULT_DATA_PACKAGE_PROFILE",
    "داتاباكاج_إعداد_افتراضي_FIELD_TYPE": "datapackage.config.DEFAULT_FIELD_TYPE",
    "داتاباكاج_إعداد_افتراضي_FIELD_فورمات": "datapackage.config.DEFAULT_FIELD_FORMAT",
    "داتاباكاج_إعداد_افتراضي_ريساورك_بروفيل": "datapackage.config.DEFAULT_RESOURCE_PROFILE",
    "داتاباكاج_إعداد_فيرسيون": "datapackage.config.VERSION",
    "داتاباكاج_ريجيستري_ريجيستري_افتراضي_ريجيستري_PATH": "datapackage.registry.Registry.DEFAULT_REGISTRY_PATH",
    "داتاباكاج_ريجيستري_ريجيستري_افتراضي_ريجيستري_URL": "datapackage.registry.Registry.DEFAULT_REGISTRY_URL",
}

IMPORT_MODULES = ['datapackage', 'datapackage.config', 'datapackage.exceptions', 'datapackage.group', 'datapackage.helpers', 'datapackage.infer', 'datapackage.package', 'datapackage.profile', 'datapackage.pushpull', 'datapackage.registry', 'datapackage.resource', 'datapackage.validate']
IMPORT_CHECK = r"(?<![\w.])(?:datapackage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATAPACKAGE_HELP = [
    "# datapackage - مكتبة datapackage للغة APL",
]

_DATAPACKAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datapackage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATAPACKAGE_CONSTS:
        return DATAPACKAGE_CONSTS[word]
    if word in DATAPACKAGE_FUNCS:
        return DATAPACKAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATAPACKAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATAPACKAGE_TOKEN.sub(_datapackage_replace, text)
