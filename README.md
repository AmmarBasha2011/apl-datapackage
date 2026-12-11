# مكتبة datapackage للغة APL

مكتبة datapackage للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `datapackage`.

## التثبيت

```
عمار مكتبة تحميل datapackage
```

أو من داخل مشروعك:

```apl
استورد datapackage
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `datapackage`، فلازم تكون متسطبة:

```
pip install datapackage
```

## الكلمات اللي بتضيفها

**63 عنصراً عربياً** (الدوال: 56، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داتاباكاج_باكاج_باكاج` | `datapackage.package.Package` | دالة |
| `داتاباكاج_باكاج_باكاج_أضف_ريساورك` | `datapackage.package.Package.add_resource` | دالة |
| `داتاباكاج_باكاج_باكاج_إلى_جسون` | `datapackage.package.Package.to_json` | دالة |
| `داتاباكاج_باكاج_باكاج_إلى_قاموس` | `datapackage.package.Package.to_dict` | دالة |
| `داتاباكاج_باكاج_باكاج_احذف_ريساورك` | `datapackage.package.Package.remove_resource` | دالة |
| `داتاباكاج_باكاج_باكاج_تكرار_يرورس` | `datapackage.package.Package.iter_errors` | دالة |
| `داتاباكاج_باكاج_باكاج_جلب_جمّع` | `datapackage.package.Package.get_group` | دالة |
| `داتاباكاج_باكاج_باكاج_جلب_ريساورك` | `datapackage.package.Package.get_resource` | دالة |
| `داتاباكاج_باكاج_باكاج_ساف` | `datapackage.package.Package.safe` | دالة |
| `داتاباكاج_باكاج_باكاج_ساف_2` | `datapackage.package.Package.save` | دالة |
| `داتاباكاج_باكاج_باكاج_فاليدات` | `datapackage.package.Package.validate` | دالة |
| `داتاباكاج_باكاج_باكاج_كوميت` | `datapackage.package.Package.commit` | دالة |
| `داتاباكاج_باكاج_باكاج_ينفير` | `datapackage.package.Package.infer` | دالة |
| `داتاباكاج_بروفيل_بروفيل` | `datapackage.profile.Profile` | دالة |
| `داتاباكاج_بروفيل_بروفيل_إلى_قاموس` | `datapackage.profile.Profile.to_dict` | دالة |
| `داتاباكاج_بروفيل_بروفيل_تكرار_يرورس` | `datapackage.profile.Profile.iter_errors` | دالة |
| `داتاباكاج_بروفيل_بروفيل_فاليدات` | `datapackage.profile.Profile.validate` | دالة |
| `داتاباكاج_بوشبول_بوش_داتاباكاج` | `datapackage.pushpull.push_datapackage` | دالة |
| `داتاباكاج_بوشبول_بول_داتاباكاج` | `datapackage.pushpull.pull_datapackage` | دالة |
| `داتاباكاج_جمّع_جمّع` | `datapackage.group.Group` | دالة |
| `داتاباكاج_جمّع_جمّع_اقرأ` | `datapackage.group.Group.read` | دالة |
| `داتاباكاج_جمّع_جمّع_تشيك_ريلاتيونس` | `datapackage.group.Group.check_relations` | دالة |
| `داتاباكاج_جمّع_جمّع_تكرار` | `datapackage.group.Group.iter` | دالة |
| `داتاباكاج_ريجيستري_ريجيستري` | `datapackage.registry.Registry` | دالة |
| `داتاباكاج_ريجيستري_ريجيستري_جلب` | `datapackage.registry.Registry.get` | دالة |
| `داتاباكاج_ريساورك_ريساورك` | `datapackage.resource.Resource` | دالة |
| `داتاباكاج_ريساورك_ريساورك_أسقط_ريلاتيونس` | `datapackage.resource.Resource.drop_relations` | دالة |
| `داتاباكاج_ريساورك_ريساورك_اقرأ` | `datapackage.resource.Resource.read` | دالة |
| `داتاباكاج_ريساورك_ريساورك_تشيك_ريلاتيونس` | `datapackage.resource.Resource.check_relations` | دالة |
| `داتاباكاج_ريساورك_ريساورك_تشيك_ينتيجريتي` | `datapackage.resource.Resource.check_integrity` | دالة |
| `داتاباكاج_ريساورك_ريساورك_تكرار` | `datapackage.resource.Resource.iter` | دالة |
| `داتاباكاج_ريساورك_ريساورك_جلب_فوريجن_مفاتيح_قيم` | `datapackage.resource.Resource.get_foreign_keys_values` | دالة |
| `داتاباكاج_ريساورك_ريساورك_راو_اقرأ` | `datapackage.resource.Resource.raw_read` | دالة |
| `داتاباكاج_ريساورك_ريساورك_راو_تكرار` | `datapackage.resource.Resource.raw_iter` | دالة |
| `داتاباكاج_ريساورك_ريساورك_ساف` | `datapackage.resource.Resource.save` | دالة |
| `داتاباكاج_ريساورك_ريساورك_كوميت` | `datapackage.resource.Resource.commit` | دالة |
| `داتاباكاج_ريساورك_ريساورك_ينفير` | `datapackage.resource.Resource.infer` | دالة |
| `داتاباكاج_هيلبيرس_جلب_ديسكريبتور_أساس_مسار` | `datapackage.helpers.get_descriptor_base_path` | دالة |
| `داتاباكاج_هيلبيرس_ديريفيرينك_باكاج_ديسكريبتور` | `datapackage.helpers.dereference_package_descriptor` | دالة |
| `داتاباكاج_هيلبيرس_ديريفيرينك_ريساورك_ديسكريبتور` | `datapackage.helpers.dereference_resource_descriptor` | دالة |
| `داتاباكاج_هيلبيرس_ريتريف_ديسكريبتور` | `datapackage.helpers.retrieve_descriptor` | دالة |
| `داتاباكاج_هيلبيرس_هل_ساف_مسار` | `datapackage.helpers.is_safe_path` | دالة |
| `داتاباكاج_هيلبيرس_يكسباند_باكاج_ديسكريبتور` | `datapackage.helpers.expand_package_descriptor` | دالة |
| `داتاباكاج_هيلبيرس_يكسباند_ريساورك_ديسكريبتور` | `datapackage.helpers.expand_resource_descriptor` | دالة |
| `داتاباكاج_هيلبيرس_يكستراكت_شا_256_هاش` | `datapackage.helpers.extract_sha256_hash` | دالة |
| `داتاباكاج_هيلبيرس_ينسور_دير` | `datapackage.helpers.ensure_dir` | دالة |
| `داتاباكاج_يكسيبتيونس_بيانات_باكاج_استثناء` | `datapackage.exceptions.DataPackageException` | دالة |
| `داتاباكاج_يكسيبتيونس_تابل_ستشيما_استثناء` | `datapackage.exceptions.TableSchemaException` | دالة |
| `داتاباكاج_يكسيبتيونس_حمّل_خطأ` | `datapackage.exceptions.LoadError` | دالة |
| `داتاباكاج_يكسيبتيونس_ريجيستري_خطأ` | `datapackage.exceptions.RegistryError` | دالة |
| `داتاباكاج_يكسيبتيونس_ريلاتيون_خطأ` | `datapackage.exceptions.RelationError` | دالة |
| `داتاباكاج_يكسيبتيونس_ستشيما_خطأ` | `datapackage.exceptions.SchemaError` | دالة |
| `داتاباكاج_يكسيبتيونس_ستوراج_خطأ` | `datapackage.exceptions.StorageError` | دالة |
| `داتاباكاج_يكسيبتيونس_فاليداتيون_خطأ` | `datapackage.exceptions.ValidationError` | دالة |
| `داتاباكاج_يكسيبتيونس_كاست_خطأ` | `datapackage.exceptions.CastError` | دالة |
| `داتاباكاج_يكسيبتيونس_ينتيجريتي_خطأ` | `datapackage.exceptions.IntegrityError` | دالة |
| `داتاباكاج_إعداد_افتراضي_DATA_باكاج_بروفيل` | `datapackage.config.DEFAULT_DATA_PACKAGE_PROFILE` | ثابت |
| `داتاباكاج_إعداد_افتراضي_FIELD_TYPE` | `datapackage.config.DEFAULT_FIELD_TYPE` | ثابت |
| `داتاباكاج_إعداد_افتراضي_FIELD_فورمات` | `datapackage.config.DEFAULT_FIELD_FORMAT` | ثابت |
| `داتاباكاج_إعداد_افتراضي_ريساورك_بروفيل` | `datapackage.config.DEFAULT_RESOURCE_PROFILE` | ثابت |
| `داتاباكاج_إعداد_فيرسيون` | `datapackage.config.VERSION` | ثابت |
| `داتاباكاج_ريجيستري_ريجيستري_افتراضي_ريجيستري_PATH` | `datapackage.registry.Registry.DEFAULT_REGISTRY_PATH` | ثابت |
| `داتاباكاج_ريجيستري_ريجيستري_افتراضي_ريجيستري_URL` | `datapackage.registry.Registry.DEFAULT_REGISTRY_URL` | ثابت |
