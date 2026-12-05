"""مولّد تلقائياً — مكتبة policyuniverse لـ APL.

مكتبة policyuniverse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية policyuniverse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POLICYUNIVERSE_FUNCS = {
    "بوليسيونيفيرس_ارن_ARN": "policyuniverse.arn.ARN",
    "بوليسيونيفيرس_اكتيون_بويلد_سيرفيك_اكتيونس_فروم_سيرفيك_بيانات": "policyuniverse.action.build_service_actions_from_service_data",
    "بوليسيونيفيرس_اكتيون_كاتيجوريس_اكتيونس_فور_كاتيجوري": "policyuniverse.action_categories.actions_for_category",
    "بوليسيونيفيرس_اكتيون_كاتيجوريس_بويلد_اكتيون_كاتيجوريس_فروم_سيرفيك_بيانات": "policyuniverse.action_categories.build_action_categories_from_service_data",
    "بوليسيونيفيرس_اكتيون_كاتيجوريس_ترانسلات_اوس_اكتيون_جراوبس": "policyuniverse.action_categories.translate_aws_action_groups",
    "بوليسيونيفيرس_اكتيون_كاتيجوريس_كاتيجوريس_فور_اكتيونس": "policyuniverse.action_categories.categories_for_actions",
    "بوليسيونيفيرس_بوليسي_بوليسي": "policyuniverse.policy.Policy",
    "بوليسيونيفيرس_بوليسي_بوليسي_اكتيون_سوماري": "policyuniverse.policy.Policy.action_summary",
    "بوليسيونيفيرس_بوليسي_بوليسي_هل_ينتيرنيت_اكسيسيبل": "policyuniverse.policy.Policy.is_internet_accessible",
    "بوليسيونيفيرس_بوليسي_بوليسي_وهوس_الويد": "policyuniverse.policy.Policy.whos_allowed",
    "بوليسيونيفيرس_بوليسي_بوليسي_ينتيرنيت_اكسيسيبل_اكتيونس": "policyuniverse.policy.Policy.internet_accessible_actions",
    "بوليسيونيفيرس_ستاتيمينت_ستاتيمينت": "policyuniverse.statement.Statement",
    "بوليسيونيفيرس_ستاتيمينت_ستاتيمينت_اكتيون_سوماري": "policyuniverse.statement.Statement.action_summary",
    "بوليسيونيفيرس_ستاتيمينت_ستاتيمينت_هل_شرط_ينتيرنيت_اكسيسيبل": "policyuniverse.statement.Statement.is_condition_internet_accessible",
    "بوليسيونيفيرس_ستاتيمينت_ستاتيمينت_هل_ينتيرنيت_اكسيسيبل": "policyuniverse.statement.Statement.is_internet_accessible",
    "بوليسيونيفيرس_ستاتيمينت_ستاتيمينت_وسيس_نوت_برينسيبال": "policyuniverse.statement.Statement.uses_not_principal",
    "بوليسيونيفيرس_ستاتيمينت_ستاتيمينت_وهوس_الويد": "policyuniverse.statement.Statement.whos_allowed",
    "بوليسيونيفيرس_كومون_هل_اري": "policyuniverse.common.is_array",
    "بوليسيونيفيرس_كومون_ينسور_اري": "policyuniverse.common.ensure_array",
    "بوليسيونيفيرس_ورجانيزاتيون_ورجانيزاتيون": "policyuniverse.organization.Organization",
    "بوليسيونيفيرس_يكسباندير_مينيميزير_جلب_اكتيونس_فروم_ستاتيمينت": "policyuniverse.expander_minimizer.get_actions_from_statement",
    "بوليسيونيفيرس_يكسباندير_مينيميزير_مينيميز_بوليسي": "policyuniverse.expander_minimizer.minimize_policy",
    "بوليسيونيفيرس_يكسباندير_مينيميزير_مينيميز_ستاتيمينت_اكتيونس": "policyuniverse.expander_minimizer.minimize_statement_actions",
    "بوليسيونيفيرس_يكسباندير_مينيميزير_يكسباند_بوليسي": "policyuniverse.expander_minimizer.expand_policy",
    "بوليسيونيفيرس_يكسباندير_مينيميزير_يكسباند_مينيميز_وفير_بوليسيس": "policyuniverse.expander_minimizer.expand_minimize_over_policies",
}

POLICYUNIVERSE_CONSTS = {
}

IMPORT_MODULES = ['policyuniverse', 'policyuniverse.action', 'policyuniverse.action_categories', 'policyuniverse.arn', 'policyuniverse.common', 'policyuniverse.expander_minimizer', 'policyuniverse.organization', 'policyuniverse.policy', 'policyuniverse.statement']
IMPORT_CHECK = r"(?<![\w.])(?:policyuniverse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POLICYUNIVERSE_HELP = [
    "# policyuniverse - مكتبة policyuniverse للغة APL",
]

_POLICYUNIVERSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _policyuniverse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POLICYUNIVERSE_CONSTS:
        return POLICYUNIVERSE_CONSTS[word]
    if word in POLICYUNIVERSE_FUNCS:
        return POLICYUNIVERSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POLICYUNIVERSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POLICYUNIVERSE_TOKEN.sub(_policyuniverse_replace, text)
