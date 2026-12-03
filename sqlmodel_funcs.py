"""مولّد تلقائياً — مكتبة sqlmodel لـ APL.

قواعد بيانات SQL بنماذج بايثون.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlmodel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLMODEL_FUNCS = {
    "سكيول_موديل_افتراضي_افتراضي": "sqlmodel.default.Default",
    "سكيول_موديل_سقل_أساس_يكسيكوتابل": "sqlmodel.sql.base.Executable",
    "سكيول_موديل_سقل_سقلتيبيس_UTC_تاريخ_وقت": "sqlmodel.sql.sqltypes.UTCDateTime",
    "سكيول_موديل_سقل_سقلتيبيس_UTC_تاريخ_وقت_بروسيس_بيند_بارام": "sqlmodel.sql.sqltypes.UTCDateTime.process_bind_param",
    "سكيول_موديل_سقل_سقلتيبيس_UTC_تاريخ_وقت_بروسيس_نتيجة_قيمة": "sqlmodel.sql.sqltypes.UTCDateTime.process_result_value",
    "سكيول_موديل_سقل_سقلتيبيس_UTC_تاريخ_وقت_كويرك_كومباريد_قيمة": "sqlmodel.sql.sqltypes.UTCDateTime.coerce_compared_value",
    "سكيول_موديل_سقل_سقلتيبيس_اوتو_نص": "sqlmodel.sql.sqltypes.AutoString",
    "سكيول_موديل_سقل_سقلتيبيس_اوتو_نص_حمّل_دياليكت_يمبل": "sqlmodel.sql.sqltypes.AutoString.load_dialect_impl",
    "سكيول_موديل_سقل_يكسبريسيون_أي": "sqlmodel.sql.expression.any_",
    "سكيول_موديل_سقل_يكسبريسيون_اسك": "sqlmodel.sql.expression.asc",
    "سكيول_موديل_سقل_يكسبريسيون_اند": "sqlmodel.sql.expression.and_",
    "سكيول_موديل_سقل_يكسبريسيون_بيتويس_نوت": "sqlmodel.sql.expression.bitwise_not",
    "سكيول_موديل_سقل_يكسبريسيون_بيتوين": "sqlmodel.sql.expression.between",
    "سكيول_موديل_سقل_يكسبريسيون_تري_كاست": "sqlmodel.sql.expression.try_cast",
    "سكيول_موديل_سقل_يكسبريسيون_ديسك": "sqlmodel.sql.expression.desc",
    "سكيول_موديل_سقل_يكسبريسيون_صف": "sqlmodel.sql.expression.tuple_",
    "سكيول_موديل_سقل_يكسبريسيون_فونكفيلتير": "sqlmodel.sql.expression.funcfilter",
    "سكيول_موديل_سقل_يكسبريسيون_كاس": "sqlmodel.sql.expression.case",
    "سكيول_موديل_سقل_يكسبريسيون_كاست": "sqlmodel.sql.expression.cast",
    "سكيول_موديل_سقل_يكسبريسيون_كل": "sqlmodel.sql.expression.all_",
    "سكيول_موديل_سقل_يكسبريسيون_كول": "sqlmodel.sql.expression.col",
    "سكيول_موديل_سقل_يكسبريسيون_كولات": "sqlmodel.sql.expression.collate",
    "سكيول_موديل_سقل_يكسبريسيون_لابيل": "sqlmodel.sql.expression.label",
    "سكيول_موديل_سقل_يكسبريسيون_مميز": "sqlmodel.sql.expression.distinct",
    "سكيول_موديل_سقل_يكسبريسيون_نوت": "sqlmodel.sql.expression.not_",
    "سكيول_موديل_سقل_يكسبريسيون_نوع_كويرك": "sqlmodel.sql.expression.type_coerce",
    "سكيول_موديل_سقل_يكسبريسيون_نولس_آخر": "sqlmodel.sql.expression.nulls_last",
    "سكيول_موديل_سقل_يكسبريسيون_نولس_أول": "sqlmodel.sql.expression.nulls_first",
    "سكيول_موديل_سقل_يكسبريسيون_ور": "sqlmodel.sql.expression.or_",
    "سكيول_موديل_سقل_يكسبريسيون_وفير": "sqlmodel.sql.expression.over",
    "سكيول_موديل_سقل_يكسبريسيون_ويثين_جمّع": "sqlmodel.sql.expression.within_group",
    "سكيول_موديل_سقل_يكسبريسيون_يكستراكت": "sqlmodel.sql.expression.extract",
    "سكيول_موديل_مين_SQL_موديل": "sqlmodel.main.SQLModel",
    "سكيول_موديل_مين_SQL_موديل_بارس_وبج": "sqlmodel.main.SQLModel.parse_obj",
    "سكيول_موديل_مين_SQL_موديل_سقلموديل_حدّث": "sqlmodel.main.SQLModel.sqlmodel_update",
    "سكيول_موديل_مين_SQL_موديل_فروم_ورم": "sqlmodel.main.SQLModel.from_orm",
    "سكيول_موديل_مين_SQL_موديل_قاموس": "sqlmodel.main.SQLModel.dict",
    "سكيول_موديل_مين_SQL_موديل_موديل_فاليدات": "sqlmodel.main.SQLModel.model_validate",
    "سكيول_موديل_مين_SQL_موديل_موديل_فرّغ": "sqlmodel.main.SQLModel.model_dump",
    "سكيول_موديل_مين_SQL_موديل_ميتاكلاس": "sqlmodel.main.SQLModelMetaclass",
    "سكيول_موديل_مين_جلب_سقلالتشيمي_نوع": "sqlmodel.main.get_sqlalchemy_type",
    "سكيول_موديل_مين_جلب_كولومن_فروم_فيلد": "sqlmodel.main.get_column_from_field",
    "سكيول_موديل_مين_ريلاتيونشيب": "sqlmodel.main.Relationship",
    "سكيول_موديل_مين_ريلاتيونشيب_معلومات": "sqlmodel.main.RelationshipInfo",
    "سكيول_موديل_مين_فيلد": "sqlmodel.main.Field",
    "سكيول_موديل_مين_فيلد_معلومات": "sqlmodel.main.FieldInfo",
    "سكيول_موديل_مين_فيلد_معلومات_ميتاداتا": "sqlmodel.main.FieldInfoMetadata",
    "سكيول_موديل_ورم_سيسيون_سيسيون": "sqlmodel.orm.session.Session",
    "سكيول_موديل_ورم_سيسيون_سيسيون_كويري": "sqlmodel.orm.session.Session.query",
    "سكيول_موديل_ورم_سيسيون_سيسيون_يكسيك": "sqlmodel.orm.session.Session.exec",
    "سكيول_موديل_ورم_سيسيون_سيسيون_يكسيكوت": "sqlmodel.orm.session.Session.execute",
    "سكيول_موديل_يكست_اسينسيو_سيسيون_اسينك_سيسيون": "sqlmodel.ext.asyncio.session.AsyncSession",
    "سكيول_موديل_يكست_اسينسيو_سيسيون_اسينك_سيسيون_يكسيك": "sqlmodel.ext.asyncio.session.AsyncSession.exec",
    "سكيول_موديل_يكست_اسينسيو_سيسيون_اسينك_سيسيون_يكسيكوت": "sqlmodel.ext.asyncio.session.AsyncSession.execute",
}

SQLMODEL_CONSTS = {
    "سكيول_موديل_مين_MAX_ITEMS_ديبريكاتيون_MSG": "sqlmodel.main.MAX_ITEMS_DEPRECATION_MSG",
    "سكيول_موديل_مين_MIN_ITEMS_ديبريكاتيون_MSG": "sqlmodel.main.MIN_ITEMS_DEPRECATION_MSG",
    "سكيول_موديل_مين_TYPE_تشيكينج": "sqlmodel.main.TYPE_CHECKING",
}

IMPORT_MODULES = ['sqlmodel', 'sqlmodel.default', 'sqlmodel.ext.asyncio.session', 'sqlmodel.main', 'sqlmodel.orm.session', 'sqlmodel.sql.base', 'sqlmodel.sql.expression', 'sqlmodel.sql.sqltypes']
IMPORT_CHECK = r"(?<![\w.])(?:sqlmodel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLMODEL_HELP = [
    "# sqlmodel - قواعد بيانات SQL بنماذج بايثون",
]

_SQLMODEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlmodel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLMODEL_CONSTS:
        return SQLMODEL_CONSTS[word]
    if word in SQLMODEL_FUNCS:
        return SQLMODEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLMODEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLMODEL_TOKEN.sub(_sqlmodel_replace, text)
