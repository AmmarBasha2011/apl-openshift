"""مولّد تلقائياً — مكتبة openshift لـ APL.

مكتبة openshift للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openshift، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENSHIFT_FUNCS = {
    "وبينشيفت_ديناميك_ابلي_ابلي": "openshift.dynamic.apply.apply",
    "وبينشيفت_ديناميك_ابلي_ابلي_باتش": "openshift.dynamic.apply.apply_patch",
    "وبينشيفت_ديناميك_ابلي_ابلي_وبجيكت": "openshift.dynamic.apply.apply_object",
    "وبينشيفت_ديناميك_ابلي_انوتات": "openshift.dynamic.apply.annotate",
    "وبينشيفت_ديناميك_ابلي_جلب_ديليتيونس": "openshift.dynamic.apply.get_deletions",
    "وبينشيفت_ديناميك_ابلي_جلب_فرق": "openshift.dynamic.apply.get_delta",
    "وبينشيفت_ديناميك_ابلي_ريكورسيف_ديف": "openshift.dynamic.apply.recursive_diff",
    "وبينشيفت_ديناميك_ابلي_ريكورسيف_قائمة_ديف": "openshift.dynamic.apply.recursive_list_diff",
    "وبينشيفت_ديناميك_ابلي_قائمة_إلى_قاموس": "openshift.dynamic.apply.list_to_dict",
    "وبينشيفت_ديناميك_ابلي_قائمة_ميرج": "openshift.dynamic.apply.list_merge",
    "وبينشيفت_ديناميك_ابلي_قاموس_ميرج": "openshift.dynamic.apply.dict_merge",
    "وبينشيفت_ديناميك_ابلي_ميرج": "openshift.dynamic.apply.merge",
    "وبينشيفت_ديناميك_ديسكوفيري_ديسكوفيرير": "openshift.dynamic.discovery.Discoverer",
    "وبينشيفت_ديناميك_ديسكوفيري_ديسكوفيرير_افتراضي_جراوبس": "openshift.dynamic.discovery.Discoverer.default_groups",
    "وبينشيفت_ديناميك_ديسكوفيري_ديسكوفيرير_جلب": "openshift.dynamic.discovery.Discoverer.get",
    "وبينشيفت_ديناميك_ديسكوفيري_ديسكوفيرير_جلب_ريساورسيس_فور_ابي_فيرسيون": "openshift.dynamic.discovery.Discoverer.get_resources_for_api_version",
    "وبينشيفت_ديناميك_ديسكوفيري_كسول_ديسكوفيرير": "openshift.dynamic.discovery.LazyDiscoverer",
    "وبينشيفت_ديناميك_ديسكوفيري_يجير_ديسكوفيرير": "openshift.dynamic.discovery.EagerDiscoverer",
    "وبينشيفت_ديناميك_ريساورك_ريساورك_قائمة": "openshift.dynamic.resource.ResourceList",
    "وبينشيفت_ديناميك_ريساورك_ريساورك_قائمة_أساس_ريساورك": "openshift.dynamic.resource.ResourceList.base_resource",
    "وبينشيفت_ديناميك_ريساورك_ريساورك_قائمة_إلى_قاموس": "openshift.dynamic.resource.ResourceList.to_dict",
    "وبينشيفت_ديناميك_ريساورك_ريساورك_قائمة_ابلي": "openshift.dynamic.resource.ResourceList.apply",
    "وبينشيفت_ديناميك_ريساورك_ريساورك_ينستانك": "openshift.dynamic.resource.ResourceInstance",
    "وبينشيفت_ديناميك_كلينت_ديناميك_كلينت": "openshift.dynamic.client.DynamicClient",
    "وبينشيفت_ديناميك_كلينت_ديناميك_كلينت_ابلي": "openshift.dynamic.client.DynamicClient.apply",
    "وبينشيفت_ديناميك_كلينت_فيرسيون_نوت_سوبورتيد_خطأ": "openshift.dynamic.client.VersionNotSupportedError",
    "وبينشيفت_ديناميك_يكسيبتيونس_ابلي_استثناء": "openshift.dynamic.exceptions.ApplyException",
    "وبينشيفت_هيلبير_هاشيس_جينيرات_هاش": "openshift.helper.hashes.generate_hash",
    "وبينشيفت_هيلبير_هاشيس_مارشال": "openshift.helper.hashes.marshal",
    "وبينشيفت_هيلبير_هاشيس_مرتب_قاموس": "openshift.helper.hashes.sorted_dict",
    "وبينشيفت_هيلبير_هاشيس_ينكود": "openshift.helper.hashes.encode",
    "وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_استثناء": "openshift.helper.userpassauth.OCPLoginException",
    "وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_ريكويست_استثناء": "openshift.helper.userpassauth.OCPLoginRequestException",
    "وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_كونفيجوراتيون": "openshift.helper.userpassauth.OCPLoginConfiguration",
    "وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_كونفيجوراتيون_جلب_توكين": "openshift.helper.userpassauth.OCPLoginConfiguration.get_token",
    "وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_كونفيجوراتيون_ديسكوفير": "openshift.helper.userpassauth.OCPLoginConfiguration.discover",
    "وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_كونفيجوراتيون_لوجاوت": "openshift.helper.userpassauth.OCPLoginConfiguration.logout",
    "وبينشيفت_هيلبير_وسيرباساوث_OCP_لوجين_كونفيجوراتيون_لوجين": "openshift.helper.userpassauth.OCPLoginConfiguration.login",
}

OPENSHIFT_CONSTS = {
    "وبينشيفت_ديناميك_ابلي_LAST_ابليد_إعداد_انوتاتيون": "openshift.dynamic.apply.LAST_APPLIED_CONFIG_ANNOTATION",
    "وبينشيفت_ديناميك_ديسكوفيري_ديسكوفيري_بريفيكس": "openshift.dynamic.discovery.DISCOVERY_PREFIX",
    "وبينشيفت_ديناميك_كلينت_HAS_كوبيرنيتيس_فاليدات": "openshift.dynamic.client.HAS_KUBERNETES_VALIDATE",
}

IMPORT_MODULES = ['openshift', 'openshift.dynamic.apply', 'openshift.dynamic.client', 'openshift.dynamic.discovery', 'openshift.dynamic.exceptions', 'openshift.dynamic.resource', 'openshift.helper.hashes', 'openshift.helper.userpassauth']
IMPORT_CHECK = r"(?<![\w.])(?:openshift)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENSHIFT_HELP = [
    "# openshift - مكتبة openshift للغة APL",
]

_OPENSHIFT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openshift_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENSHIFT_CONSTS:
        return OPENSHIFT_CONSTS[word]
    if word in OPENSHIFT_FUNCS:
        return OPENSHIFT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENSHIFT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENSHIFT_TOKEN.sub(_openshift_replace, text)
