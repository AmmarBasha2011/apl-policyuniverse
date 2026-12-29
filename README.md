Last updated: 2026-12-05

# مكتبة policyuniverse للغة APL

مكتبة policyuniverse للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `policyuniverse`.

## التثبيت

```
عمار مكتبة تحميل policyuniverse
```

أو من داخل مشروعك:

```apl
استورد policyuniverse
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `policyuniverse`، فلازم تكون متسطبة:

```
pip install policyuniverse
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 25، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوليسيونيفيرس_ارن_ARN` | `policyuniverse.arn.ARN` | دالة |
| `بوليسيونيفيرس_اكتيون_بويلد_سيرفيك_اكتيونس_فروم_سيرفيك_بيانات` | `policyuniverse.action.build_service_actions_from_service_data` | دالة |
| `بوليسيونيفيرس_اكتيون_كاتيجوريس_اكتيونس_فور_كاتيجوري` | `policyuniverse.action_categories.actions_for_category` | دالة |
| `بوليسيونيفيرس_اكتيون_كاتيجوريس_بويلد_اكتيون_كاتيجوريس_فروم_سيرفيك_بيانات` | `policyuniverse.action_categories.build_action_categories_from_service_data` | دالة |
| `بوليسيونيفيرس_اكتيون_كاتيجوريس_ترانسلات_اوس_اكتيون_جراوبس` | `policyuniverse.action_categories.translate_aws_action_groups` | دالة |
| `بوليسيونيفيرس_اكتيون_كاتيجوريس_كاتيجوريس_فور_اكتيونس` | `policyuniverse.action_categories.categories_for_actions` | دالة |
| `بوليسيونيفيرس_بوليسي_بوليسي` | `policyuniverse.policy.Policy` | دالة |
| `بوليسيونيفيرس_بوليسي_بوليسي_اكتيون_سوماري` | `policyuniverse.policy.Policy.action_summary` | دالة |
| `بوليسيونيفيرس_بوليسي_بوليسي_هل_ينتيرنيت_اكسيسيبل` | `policyuniverse.policy.Policy.is_internet_accessible` | دالة |
| `بوليسيونيفيرس_بوليسي_بوليسي_وهوس_الويد` | `policyuniverse.policy.Policy.whos_allowed` | دالة |
| `بوليسيونيفيرس_بوليسي_بوليسي_ينتيرنيت_اكسيسيبل_اكتيونس` | `policyuniverse.policy.Policy.internet_accessible_actions` | دالة |
| `بوليسيونيفيرس_ستاتيمينت_ستاتيمينت` | `policyuniverse.statement.Statement` | دالة |
| `بوليسيونيفيرس_ستاتيمينت_ستاتيمينت_اكتيون_سوماري` | `policyuniverse.statement.Statement.action_summary` | دالة |
| `بوليسيونيفيرس_ستاتيمينت_ستاتيمينت_هل_شرط_ينتيرنيت_اكسيسيبل` | `policyuniverse.statement.Statement.is_condition_internet_accessible` | دالة |
| `بوليسيونيفيرس_ستاتيمينت_ستاتيمينت_هل_ينتيرنيت_اكسيسيبل` | `policyuniverse.statement.Statement.is_internet_accessible` | دالة |
| `بوليسيونيفيرس_ستاتيمينت_ستاتيمينت_وسيس_نوت_برينسيبال` | `policyuniverse.statement.Statement.uses_not_principal` | دالة |
| `بوليسيونيفيرس_ستاتيمينت_ستاتيمينت_وهوس_الويد` | `policyuniverse.statement.Statement.whos_allowed` | دالة |
| `بوليسيونيفيرس_كومون_هل_اري` | `policyuniverse.common.is_array` | دالة |
| `بوليسيونيفيرس_كومون_ينسور_اري` | `policyuniverse.common.ensure_array` | دالة |
| `بوليسيونيفيرس_ورجانيزاتيون_ورجانيزاتيون` | `policyuniverse.organization.Organization` | دالة |
| `بوليسيونيفيرس_يكسباندير_مينيميزير_جلب_اكتيونس_فروم_ستاتيمينت` | `policyuniverse.expander_minimizer.get_actions_from_statement` | دالة |
| `بوليسيونيفيرس_يكسباندير_مينيميزير_مينيميز_بوليسي` | `policyuniverse.expander_minimizer.minimize_policy` | دالة |
| `بوليسيونيفيرس_يكسباندير_مينيميزير_مينيميز_ستاتيمينت_اكتيونس` | `policyuniverse.expander_minimizer.minimize_statement_actions` | دالة |
| `بوليسيونيفيرس_يكسباندير_مينيميزير_يكسباند_بوليسي` | `policyuniverse.expander_minimizer.expand_policy` | دالة |
| `بوليسيونيفيرس_يكسباندير_مينيميزير_يكسباند_مينيميز_وفير_بوليسيس` | `policyuniverse.expander_minimizer.expand_minimize_over_policies` | دالة |
