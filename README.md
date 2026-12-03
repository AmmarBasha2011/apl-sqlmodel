# مكتبة sqlmodel للغة APL

قواعد بيانات SQL بنماذج بايثون. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sqlmodel`.

## التثبيت

```
عمار مكتبة تحميل sqlmodel
```

أو من داخل مشروعك:

```apl
استورد sqlmodel
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sqlmodel`، فلازم تكون متسطبة:

```
pip install sqlmodel
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 54، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكيول_موديل_افتراضي_افتراضي` | `sqlmodel.default.Default` | دالة |
| `سكيول_موديل_سقل_أساس_يكسيكوتابل` | `sqlmodel.sql.base.Executable` | دالة |
| `سكيول_موديل_سقل_سقلتيبيس_UTC_تاريخ_وقت` | `sqlmodel.sql.sqltypes.UTCDateTime` | دالة |
| `سكيول_موديل_سقل_سقلتيبيس_UTC_تاريخ_وقت_بروسيس_بيند_بارام` | `sqlmodel.sql.sqltypes.UTCDateTime.process_bind_param` | دالة |
| `سكيول_موديل_سقل_سقلتيبيس_UTC_تاريخ_وقت_بروسيس_نتيجة_قيمة` | `sqlmodel.sql.sqltypes.UTCDateTime.process_result_value` | دالة |
| `سكيول_موديل_سقل_سقلتيبيس_UTC_تاريخ_وقت_كويرك_كومباريد_قيمة` | `sqlmodel.sql.sqltypes.UTCDateTime.coerce_compared_value` | دالة |
| `سكيول_موديل_سقل_سقلتيبيس_اوتو_نص` | `sqlmodel.sql.sqltypes.AutoString` | دالة |
| `سكيول_موديل_سقل_سقلتيبيس_اوتو_نص_حمّل_دياليكت_يمبل` | `sqlmodel.sql.sqltypes.AutoString.load_dialect_impl` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_أي` | `sqlmodel.sql.expression.any_` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_اسك` | `sqlmodel.sql.expression.asc` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_اند` | `sqlmodel.sql.expression.and_` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_بيتويس_نوت` | `sqlmodel.sql.expression.bitwise_not` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_بيتوين` | `sqlmodel.sql.expression.between` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_تري_كاست` | `sqlmodel.sql.expression.try_cast` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_ديسك` | `sqlmodel.sql.expression.desc` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_صف` | `sqlmodel.sql.expression.tuple_` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_فونكفيلتير` | `sqlmodel.sql.expression.funcfilter` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_كاس` | `sqlmodel.sql.expression.case` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_كاست` | `sqlmodel.sql.expression.cast` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_كل` | `sqlmodel.sql.expression.all_` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_كول` | `sqlmodel.sql.expression.col` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_كولات` | `sqlmodel.sql.expression.collate` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_لابيل` | `sqlmodel.sql.expression.label` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_مميز` | `sqlmodel.sql.expression.distinct` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_نوت` | `sqlmodel.sql.expression.not_` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_نوع_كويرك` | `sqlmodel.sql.expression.type_coerce` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_نولس_آخر` | `sqlmodel.sql.expression.nulls_last` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_نولس_أول` | `sqlmodel.sql.expression.nulls_first` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_ور` | `sqlmodel.sql.expression.or_` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_وفير` | `sqlmodel.sql.expression.over` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_ويثين_جمّع` | `sqlmodel.sql.expression.within_group` | دالة |
| `سكيول_موديل_سقل_يكسبريسيون_يكستراكت` | `sqlmodel.sql.expression.extract` | دالة |
| `سكيول_موديل_مين_SQL_موديل` | `sqlmodel.main.SQLModel` | دالة |
| `سكيول_موديل_مين_SQL_موديل_بارس_وبج` | `sqlmodel.main.SQLModel.parse_obj` | دالة |
| `سكيول_موديل_مين_SQL_موديل_سقلموديل_حدّث` | `sqlmodel.main.SQLModel.sqlmodel_update` | دالة |
| `سكيول_موديل_مين_SQL_موديل_فروم_ورم` | `sqlmodel.main.SQLModel.from_orm` | دالة |
| `سكيول_موديل_مين_SQL_موديل_قاموس` | `sqlmodel.main.SQLModel.dict` | دالة |
| `سكيول_موديل_مين_SQL_موديل_موديل_فاليدات` | `sqlmodel.main.SQLModel.model_validate` | دالة |
| `سكيول_موديل_مين_SQL_موديل_موديل_فرّغ` | `sqlmodel.main.SQLModel.model_dump` | دالة |
| `سكيول_موديل_مين_SQL_موديل_ميتاكلاس` | `sqlmodel.main.SQLModelMetaclass` | دالة |
| `سكيول_موديل_مين_جلب_سقلالتشيمي_نوع` | `sqlmodel.main.get_sqlalchemy_type` | دالة |
| `سكيول_موديل_مين_جلب_كولومن_فروم_فيلد` | `sqlmodel.main.get_column_from_field` | دالة |
| `سكيول_موديل_مين_ريلاتيونشيب` | `sqlmodel.main.Relationship` | دالة |
| `سكيول_موديل_مين_ريلاتيونشيب_معلومات` | `sqlmodel.main.RelationshipInfo` | دالة |
| `سكيول_موديل_مين_فيلد` | `sqlmodel.main.Field` | دالة |
| `سكيول_موديل_مين_فيلد_معلومات` | `sqlmodel.main.FieldInfo` | دالة |
| `سكيول_موديل_مين_فيلد_معلومات_ميتاداتا` | `sqlmodel.main.FieldInfoMetadata` | دالة |
| `سكيول_موديل_ورم_سيسيون_سيسيون` | `sqlmodel.orm.session.Session` | دالة |
| `سكيول_موديل_ورم_سيسيون_سيسيون_كويري` | `sqlmodel.orm.session.Session.query` | دالة |
| `سكيول_موديل_ورم_سيسيون_سيسيون_يكسيك` | `sqlmodel.orm.session.Session.exec` | دالة |
| `سكيول_موديل_ورم_سيسيون_سيسيون_يكسيكوت` | `sqlmodel.orm.session.Session.execute` | دالة |
| `سكيول_موديل_يكست_اسينسيو_سيسيون_اسينك_سيسيون` | `sqlmodel.ext.asyncio.session.AsyncSession` | دالة |
| `سكيول_موديل_يكست_اسينسيو_سيسيون_اسينك_سيسيون_يكسيك` | `sqlmodel.ext.asyncio.session.AsyncSession.exec` | دالة |
| `سكيول_موديل_يكست_اسينسيو_سيسيون_اسينك_سيسيون_يكسيكوت` | `sqlmodel.ext.asyncio.session.AsyncSession.execute` | دالة |
| `سكيول_موديل_مين_MAX_ITEMS_ديبريكاتيون_MSG` | `sqlmodel.main.MAX_ITEMS_DEPRECATION_MSG` | ثابت |
| `سكيول_موديل_مين_MIN_ITEMS_ديبريكاتيون_MSG` | `sqlmodel.main.MIN_ITEMS_DEPRECATION_MSG` | ثابت |
| `سكيول_موديل_مين_TYPE_تشيكينج` | `sqlmodel.main.TYPE_CHECKING` | ثابت |
