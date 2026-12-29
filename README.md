Last updated: 2026-12-05

# مكتبة openshift للغة APL

مكتبة openshift للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `openshift`.

## التثبيت

```
عمار مكتبة تحميل openshift
```

أو من داخل مشروعك:

```apl
استورد openshift
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `openshift`، فلازم تكون متسطبة:

```
pip install openshift
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 38، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبينشيفت_ديناميك_ابلي_ابلي` | `openshift.dynamic.apply.apply` | دالة |
| `وبينشيفت_ديناميك_ابلي_ابلي_باتش` | `openshift.dynamic.apply.apply_patch` | دالة |
| `وبينشيفت_ديناميك_ابلي_ابلي_وبجيكت` | `openshift.dynamic.apply.apply_object` | دالة |
| `وبينشيفت_ديناميك_ابلي_انوتات` | `openshift.dynamic.apply.annotate` | دالة |
| `وبينشيفت_ديناميك_ابلي_جلب_ديليتيونس` | `openshift.dynamic.apply.get_deletions` | دالة |
| `وبينشيفت_ديناميك_ابلي_جلب_فرق` | `openshift.dynamic.apply.get_delta` | دالة |
| `وبينشيفت_ديناميك_ابلي_ريكورسيف_ديف` | `openshift.dynamic.apply.recursive_diff` | دالة |
| `وبينشيفت_ديناميك_ابلي_ريكورسيف_قائمة_ديف` | `openshift.dynamic.apply.recursive_list_diff` | دالة |
| `وبينشيفت_ديناميك_ابلي_قائمة_إلى_قاموس` | `openshift.dynamic.apply.list_to_dict` | دالة |
| `وبينشيفت_ديناميك_ابلي_قائمة_ميرج` | `openshift.dynamic.apply.list_merge` | دالة |
| `وبينشيفت_ديناميك_ابلي_قاموس_ميرج` | `openshift.dynamic.apply.dict_merge` | دالة |
| `وبينشيفت_ديناميك_ابلي_ميرج` | `openshift.dynamic.apply.merge` | دالة |
| `وبينشيفت_ديناميك_ديسكوفيري_ديسكوفيرير` | `openshift.dynamic.discovery.Discoverer` | دالة |
| `وبينشيفت_ديناميك_ديسكوفيري_ديسكوفيرير_افتراضي_جراوبس` | `openshift.dynamic.discovery.Discoverer.default_groups` | دالة |
| `وبينشيفت_ديناميك_ديسكوفيري_ديسكوفيرير_جلب` | `openshift.dynamic.discovery.Discoverer.get` | دالة |
| `وبينشيفت_ديناميك_ديسكوفيري_ديسكوفيرير_جلب_ريساورسيس_فور_ابي_فيرسيون` | `openshift.dynamic.discovery.Discoverer.get_resources_for_api_version` | دالة |
| `وبينشيفت_ديناميك_ديسكوفيري_كسول_ديسكوفيرير` | `openshift.dynamic.discovery.LazyDiscoverer` | دالة |
| `وبينشيفت_ديناميك_ديسكوفيري_يجير_ديسكوفيرير` | `openshift.dynamic.discovery.EagerDiscoverer` | دالة |
| `وبينشيفت_ديناميك_ريساورك_ريساورك_قائمة` | `openshift.dynamic.resource.ResourceList` | دالة |
| `وبينشيفت_ديناميك_ريساورك_ريساورك_قائمة_أساس_ريساورك` | `openshift.dynamic.resource.ResourceList.base_resource` | دالة |
| `وبينشيفت_ديناميك_ريساورك_ريساورك_قائمة_إلى_قاموس` | `openshift.dynamic.resource.ResourceList.to_dict` | دالة |
| `وبينشيفت_ديناميك_ريساورك_ريساورك_قائمة_ابلي` | `openshift.dynamic.resource.ResourceList.apply` | دالة |
| `وبينشيفت_ديناميك_ريساورك_ريساورك_ينستانك` | `openshift.dynamic.resource.ResourceInstance` | دالة |
| `وبينشيفت_ديناميك_كلينت_ديناميك_كلينت` | `openshift.dynamic.client.DynamicClient` | دالة |
| `وبينشيفت_ديناميك_كلينت_ديناميك_كلينت_ابلي` | `openshift.dynamic.client.DynamicClient.apply` | دالة |
| `وبينشيفت_ديناميك_كلينت_فيرسيون_نوت_سوبورتيد_خطأ` | `openshift.dynamic.client.VersionNotSupportedError` | دالة |
| `وبينشيفت_ديناميك_يكسيبتيونس_ابلي_استثناء` | `openshift.dynamic.exceptions.ApplyException` | دالة |
| `وبينشيفت_هيلبير_هاشيس_جينيرات_هاش` | `openshift.helper.hashes.generate_hash` | دالة |
| `وبينشيفت_هيلبير_هاشيس_مارشال` | `openshift.helper.hashes.marshal` | دالة |
| `وبينشيفت_هيلبير_هاشيس_مرتب_قاموس` | `openshift.helper.hashes.sorted_dict` | دالة |
| `وبينشيفت_هيلبير_هاشيس_ينكود` | `openshift.helper.hashes.encode` | دالة |
| `وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_استثناء` | `openshift.helper.userpassauth.OCPLoginException` | دالة |
| `وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_ريكويست_استثناء` | `openshift.helper.userpassauth.OCPLoginRequestException` | دالة |
| `وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_كونفيجوراتيون` | `openshift.helper.userpassauth.OCPLoginConfiguration` | دالة |
| `وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_كونفيجوراتيون_جلب_توكين` | `openshift.helper.userpassauth.OCPLoginConfiguration.get_token` | دالة |
| `وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_كونفيجوراتيون_ديسكوفير` | `openshift.helper.userpassauth.OCPLoginConfiguration.discover` | دالة |
| `وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_كونفيجوراتيون_لوجاوت` | `openshift.helper.userpassauth.OCPLoginConfiguration.logout` | دالة |
| `وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_كونفيجوراتيون_لوجين` | `openshift.helper.userpassauth.OCPLoginConfiguration.login` | دالة |
| `وبينشيفت_ديناميك_ابلي_LAST_ابليد_إعداد_انوتاتيون` | `openshift.dynamic.apply.LAST_APPLIED_CONFIG_ANNOTATION` | ثابت |
| `وبينشيفت_ديناميك_ديسكوفيري_ديسكوفيري_بريفيكس` | `openshift.dynamic.discovery.DISCOVERY_PREFIX` | ثابت |
| `وبينشيفت_ديناميك_كلينت_HAS_كوبيرنيتيس_فاليدات` | `openshift.dynamic.client.HAS_KUBERNETES_VALIDATE` | ثابت |
