"""مولّد تلقائياً — مكتبة oslo_reports لـ APL.

مكتبة oslo_reports للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_reports، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_REPORTS_FUNCS = {
    "وسلو_ريبورتس_جورو_ميديتاتيون_ريبورت_جورو_ميديتاتيون": "oslo_reports.guru_meditation_report.GuruMeditation",
    "وسلو_ريبورتس_جورو_ميديتاتيون_ريبورت_جورو_ميديتاتيون_ريجيستير_سيكتيون": "oslo_reports.guru_meditation_report.GuruMeditation.register_section",
    "وسلو_ريبورتس_جورو_ميديتاتيون_ريبورت_جورو_ميديتاتيون_سيتوب_اوتورون": "oslo_reports.guru_meditation_report.GuruMeditation.setup_autorun",
    "وسلو_ريبورتس_جورو_ميديتاتيون_ريبورت_جورو_ميديتاتيون_شغّل": "oslo_reports.guru_meditation_report.GuruMeditation.run",
    "وسلو_ريبورتس_جورو_ميديتاتيون_ريبورت_جورو_ميديتاتيون_هاندل_سيجنال": "oslo_reports.guru_meditation_report.GuruMeditation.handle_signal",
    "وسلو_ريبورتس_جورو_ميديتاتيون_ريبورت_نص_جورو_ميديتاتيون": "oslo_reports.guru_meditation_report.TextGuruMeditation",
    "وسلو_ريبورتس_جينيراتورس_بروسيس_بروسيس_ريبورت_جينيراتور": "oslo_reports.generators.process.ProcessReportGenerator",
    "وسلو_ريبورتس_جينيراتورس_ثريدينج_ثريد_ريبورت_جينيراتور": "oslo_reports.generators.threading.ThreadReportGenerator",
    "وسلو_ريبورتس_جينيراتورس_ثريدينج_جرين_ثريد_ريبورت_جينيراتور": "oslo_reports.generators.threading.GreenThreadReportGenerator",
    "وسلو_ريبورتس_جينيراتورس_فيرسيون_باكاج_ريبورت_جينيراتور": "oslo_reports.generators.version.PackageReportGenerator",
    "وسلو_ريبورتس_جينيراتورس_كونف_إعداد_ريبورت_جينيراتور": "oslo_reports.generators.conf.ConfigReportGenerator",
    "وسلو_ريبورتس_ريبورت_باسيك_ريبورت": "oslo_reports.report.BasicReport",
    "وسلو_ريبورتس_ريبورت_باسيك_ريبورت_أضف_سيكتيون": "oslo_reports.report.BasicReport.add_section",
    "وسلو_ريبورتس_ريبورت_باسيك_ريبورت_شغّل": "oslo_reports.report.BasicReport.run",
    "وسلو_ريبورتس_ريبورت_ريبورت_سيكتيون": "oslo_reports.report.ReportSection",
    "وسلو_ريبورتس_ريبورت_ريبورت_من_نوع": "oslo_reports.report.ReportOfType",
    "وسلو_ريبورتس_ريبورت_ريبورت_من_نوع_أضف_سيكتيون": "oslo_reports.report.ReportOfType.add_section",
    "وسلو_ريبورتس_ريبورت_نص_ريبورت": "oslo_reports.report.TextReport",
    "وسلو_ريبورتس_ريبورت_نص_ريبورت_أضف_سيكتيون": "oslo_reports.report.TextReport.add_section",
    "وسلو_ريبورتس_عروض_جسون_جينيريك_باسيك_مفتاح_قيمة_عرض": "oslo_reports.views.json.generic.BasicKeyValueView",
    "وسلو_ريبورتس_عروض_جسون_جينيريك_مفتاح_قيمة_عرض": "oslo_reports.views.json.generic.KeyValueView",
    "وسلو_ريبورتس_عروض_جينجا_عرض_جينجا_عرض": "oslo_reports.views.jinja_view.JinjaView",
    "وسلو_ريبورتس_عروض_كسمل_جينيريك_مفتاح_قيمة_عرض": "oslo_reports.views.xml.generic.KeyValueView",
    "وسلو_ريبورتس_عروض_نص_بروسيس_بروسيس_عرض": "oslo_reports.views.text.process.ProcessView",
    "وسلو_ريبورتس_عروض_نص_ثريدينج_ثريد_عرض": "oslo_reports.views.text.threading.ThreadView",
    "وسلو_ريبورتس_عروض_نص_ثريدينج_جرين_ثريد_عرض": "oslo_reports.views.text.threading.GreenThreadView",
    "وسلو_ريبورتس_عروض_نص_ثريدينج_ستاك_تراك_عرض": "oslo_reports.views.text.threading.StackTraceView",
    "وسلو_ريبورتس_عروض_نص_جينيريك_باسيك_مفتاح_قيمة_عرض": "oslo_reports.views.text.generic.BasicKeyValueView",
    "وسلو_ريبورتس_عروض_نص_جينيريك_تابل_عرض": "oslo_reports.views.text.generic.TableView",
    "وسلو_ريبورتس_عروض_نص_جينيريك_مفتاح_قيمة_عرض": "oslo_reports.views.text.generic.KeyValueView",
    "وسلو_ريبورتس_عروض_نص_جينيريك_مولتي_عرض": "oslo_reports.views.text.generic.MultiView",
    "وسلو_ريبورتس_عروض_نص_هيدير_تيتليد_عرض": "oslo_reports.views.text.header.TitledView",
    "وسلو_ريبورتس_عروض_نص_هيدير_هيدير_عرض": "oslo_reports.views.text.header.HeaderView",
    "وسلو_ريبورتس_موديلس_أساس_ريبورت_موديل": "oslo_reports.models.base.ReportModel",
    "وسلو_ريبورتس_موديلس_أساس_ريبورت_موديل_ضبط_كورينت_عرض_نوع": "oslo_reports.models.base.ReportModel.set_current_view_type",
    "وسلو_ريبورتس_موديلس_بروسيس_بروسيس_موديل": "oslo_reports.models.process.ProcessModel",
    "وسلو_ريبورتس_موديلس_ثريدينج_ثريد_موديل": "oslo_reports.models.threading.ThreadModel",
    "وسلو_ريبورتس_موديلس_ثريدينج_جرين_ثريد_موديل": "oslo_reports.models.threading.GreenThreadModel",
    "وسلو_ريبورتس_موديلس_ثريدينج_ستاك_تراك_موديل": "oslo_reports.models.threading.StackTraceModel",
    "وسلو_ريبورتس_موديلس_فيرسيون_باكاج_موديل": "oslo_reports.models.version.PackageModel",
    "وسلو_ريبورتس_موديلس_كونف_إعداد_موديل": "oslo_reports.models.conf.ConfigModel",
    "وسلو_ريبورتس_موديلس_ويث_افتراضي_عروض_موديل_ويث_افتراضي_عروض": "oslo_reports.models.with_default_views.ModelWithDefaultViews",
    "وسلو_ريبورتس_موديلس_ويث_افتراضي_عروض_موديل_ويث_افتراضي_عروض_ضبط_كورينت_عرض_نوع": "oslo_reports.models.with_default_views.ModelWithDefaultViews.set_current_view_type",
    "وسلو_ريبورتس_وبتس_ضبط_ديفاولتس": "oslo_reports.opts.set_defaults",
    "وسلو_ريبورتس_وبتس_قائمة_وبتس": "oslo_reports.opts.list_opts",
}

OSLO_REPORTS_CONSTS = {
    "وسلو_ريبورتس_عروض_جسون_جينيريك_TYPE_تشيكينج": "oslo_reports.views.json.generic.TYPE_CHECKING",
    "وسلو_ريبورتس_عروض_كسمل_جينيريك_TYPE_تشيكينج": "oslo_reports.views.xml.generic.TYPE_CHECKING",
    "وسلو_ريبورتس_عروض_نص_بروسيس_بروسيس_عرض_VIEW_TEXT": "oslo_reports.views.text.process.ProcessView.VIEW_TEXT",
    "وسلو_ريبورتس_عروض_نص_ثريدينج_TYPE_تشيكينج": "oslo_reports.views.text.threading.TYPE_CHECKING",
    "وسلو_ريبورتس_عروض_نص_ثريدينج_ثريد_عرض_فورمات_STR": "oslo_reports.views.text.threading.ThreadView.FORMAT_STR",
    "وسلو_ريبورتس_عروض_نص_ثريدينج_جرين_ثريد_عرض_فورمات_STR": "oslo_reports.views.text.threading.GreenThreadView.FORMAT_STR",
    "وسلو_ريبورتس_عروض_نص_ثريدينج_ستاك_تراك_عرض_VIEW_TEXT": "oslo_reports.views.text.threading.StackTraceView.VIEW_TEXT",
    "وسلو_ريبورتس_عروض_نص_هيدير_تيتليد_عرض_فورمات_STR": "oslo_reports.views.text.header.TitledView.FORMAT_STR",
}

IMPORT_MODULES = ['oslo_reports', 'oslo_reports.generators.conf', 'oslo_reports.generators.process', 'oslo_reports.generators.threading', 'oslo_reports.generators.version', 'oslo_reports.guru_meditation_report', 'oslo_reports.models.base', 'oslo_reports.models.conf', 'oslo_reports.models.process', 'oslo_reports.models.threading', 'oslo_reports.models.version', 'oslo_reports.models.with_default_views', 'oslo_reports.opts', 'oslo_reports.report', 'oslo_reports.views.jinja_view', 'oslo_reports.views.json.generic', 'oslo_reports.views.text.generic', 'oslo_reports.views.text.header', 'oslo_reports.views.text.process', 'oslo_reports.views.text.threading', 'oslo_reports.views.xml.generic']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_reports)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_REPORTS_HELP = [
    "# oslo_reports - مكتبة oslo_reports للغة APL",
]

_OSLO_REPORTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_reports_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_REPORTS_CONSTS:
        return OSLO_REPORTS_CONSTS[word]
    if word in OSLO_REPORTS_FUNCS:
        return OSLO_REPORTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_REPORTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_REPORTS_TOKEN.sub(_oslo_reports_replace, text)
