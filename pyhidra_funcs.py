"""مولّد تلقائياً — مكتبة pyhidra لـ APL.

مكتبة pyhidra للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyhidra، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYHIDRA_FUNCS = {
    "بيهيدرا_جافاك_جافا_كومبيل": "pyhidra.javac.java_compile",
    "بيهيدرا_جوي_جلب_كورينت_ينتيربريتير": "pyhidra.gui.get_current_interpreter",
    "بيهيدرا_جوي_جوي": "pyhidra.gui.gui",
    "بيهيدرا_سكريبت_بي_غيدرا_سكريبت": "pyhidra.script.PyGhidraScript",
    "بيهيدرا_سكريبت_بي_غيدرا_سكريبت_جلب_ستاتيك": "pyhidra.script.PyGhidraScript.get_static",
    "بيهيدرا_سكريبت_بي_غيدرا_سكريبت_جلب_ستاتيك_عرض": "pyhidra.script.PyGhidraScript.get_static_view",
    "بيهيدرا_سكريبت_بي_غيدرا_سكريبت_شغّل": "pyhidra.script.PyGhidraScript.run",
    "بيهيدرا_سكريبت_بي_غيدرا_سكريبت_ضبط": "pyhidra.script.PyGhidraScript.set",
    "بيهيدرا_سكريبت_جلب_كورينت_ينتيربريتير": "pyhidra.script.get_current_interpreter",
    "بيهيدرا_فيرسيون_ابليكاتيون_معلومات": "pyhidra.version.ApplicationInfo",
    "بيهيدرا_فيرسيون_ابليكاتيون_معلومات_فروم_ملف": "pyhidra.version.ApplicationInfo.from_file",
    "بيهيدرا_فيرسيون_يكستينسيون_ديتيلس": "pyhidra.version.ExtensionDetails",
    "بيهيدرا_فيرسيون_يكستينسيون_ديتيلس_فروم_ملف": "pyhidra.version.ExtensionDetails.from_file",
    "بيهيدرا_كور_افتح_بروجرام": "pyhidra.core.open_program",
    "بيهيدرا_كور_بدء": "pyhidra.core.start",
    "بيهيدرا_كور_ستارتيد": "pyhidra.core.started",
    "بيهيدرا_كور_شغّل_سكريبت": "pyhidra.core.run_script",
    "بيهيدرا_كونفيرتيرس_مسار_إلى_ملف": "pyhidra.converters.pathToFile",
    "بيهيدرا_كونفيرتيرس_مسار_إلى_نص": "pyhidra.converters.pathToString",
    "بيهيدرا_لاونتشير_بيهيدرا_لاونتشير": "pyhidra.launcher.PyhidraLauncher",
    "بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_أضف_فمارجس": "pyhidra.launcher.PyhidraLauncher.add_vmargs",
    "بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_أضف_كلاس_فيليس": "pyhidra.launcher.PyhidraLauncher.add_class_files",
    "بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_أضف_كلاسباثس": "pyhidra.launcher.PyhidraLauncher.add_classpaths",
    "بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_بدء": "pyhidra.launcher.PyhidraLauncher.start",
    "بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_تشيك_غيدرا_فيرسيون": "pyhidra.launcher.PyhidraLauncher.check_ghidra_version",
    "بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_جلب_ينستال_مسار": "pyhidra.launcher.PyhidraLauncher.get_install_path",
    "بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_ونينستال_بلوجين": "pyhidra.launcher.PyhidraLauncher.uninstall_plugin",
    "بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_يملك_لاونتشيد": "pyhidra.launcher.PyhidraLauncher.has_launched",
    "بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_ينستال_بلوجين": "pyhidra.launcher.PyhidraLauncher.install_plugin",
    "بيهيدرا_لاونتشير_جوي_بيهيدرا_لاونتشير": "pyhidra.launcher.GuiPyhidraLauncher",
    "بيهيدرا_لاونتشير_جوي_بيهيدرا_لاونتشير_بوبوب_خطأ": "pyhidra.launcher.GuiPyhidraLauncher.popup_error",
    "بيهيدرا_لاونتشير_ديفيريد_بيهيدرا_لاونتشير": "pyhidra.launcher.DeferredPyhidraLauncher",
    "بيهيدرا_لاونتشير_ديفيريد_بيهيدرا_لاونتشير_ينيتياليز_غيدرا": "pyhidra.launcher.DeferredPyhidraLauncher.initialize_ghidra",
    "بيهيدرا_لاونتشير_هيدليس_بيهيدرا_لاونتشير": "pyhidra.launcher.HeadlessPyhidraLauncher",
    "بيهيدرا_لينوكس_شورتكوت_إنشاء_شورتكوت": "pyhidra.linux_shortcut.create_shortcut",
    "بيهيدرا_لينوكس_شورتكوت_احذف_شورتكوت": "pyhidra.linux_shortcut.remove_shortcut",
    "بيهيدرا_لينوكس_شورتكوت_يكستراكت_بنج": "pyhidra.linux_shortcut.extract_png",
    "بيهيدرا_ماك_شورتكوت_إنشاء_شورتكوت": "pyhidra.mac_shortcut.create_shortcut",
    "بيهيدرا_ماك_شورتكوت_اب_بويلدير": "pyhidra.mac_shortcut.AppBuilder",
    "بيهيدرا_ماك_شورتكوت_اب_بويلدير_إنشاء_كود_ريساورسيس": "pyhidra.mac_shortcut.AppBuilder.create_code_resources",
    "بيهيدرا_ماك_شورتكوت_اب_بويلدير_إنشاء_معلومات_بليست": "pyhidra.mac_shortcut.AppBuilder.create_info_plist",
    "بيهيدرا_ماك_شورتكوت_اب_بويلدير_إنشاء_يكس": "pyhidra.mac_shortcut.AppBuilder.create_exe",
    "بيهيدرا_ماك_شورتكوت_اب_بويلدير_إنشاء_يكون": "pyhidra.mac_shortcut.AppBuilder.create_icon",
    "بيهيدرا_ماك_شورتكوت_اب_بويلدير_كونتينتس": "pyhidra.mac_shortcut.AppBuilder.contents",
    "بيهيدرا_ماك_شورتكوت_اب_بويلدير_موف": "pyhidra.mac_shortcut.AppBuilder.move",
    "بيهيدرا_ماك_شورتكوت_اب_بويلدير_يكون_مسار": "pyhidra.mac_shortcut.AppBuilder.icon_path",
    "بيهيدرا_ماك_شورتكوت_احذف_شورتكوت": "pyhidra.mac_shortcut.remove_shortcut",
    "بيهيدرا_وين_شورتكوت_إنشاء_شورتكوت": "pyhidra.win_shortcut.create_shortcut",
    "بيهيدرا_وين_شورتكوت_احذف_شورتكوت": "pyhidra.win_shortcut.remove_shortcut",
}

PYHIDRA_CONSTS = {
    "بيهيدرا_فيرسيون_مينيموم_غيدرا_فيرسيون": "pyhidra.version.MINIMUM_GHIDRA_VERSION",
    "بيهيدرا_كور_TYPE_تشيكينج": "pyhidra.core.TYPE_CHECKING",
    "بيهيدرا_لاونتشير_مينيموم_غيدرا_فيرسيون": "pyhidra.launcher.MINIMUM_GHIDRA_VERSION",
    "بيهيدرا_ماك_شورتكوت_CODE_ريساورسيس": "pyhidra.mac_shortcut.CODE_RESOURCES",
    "بيهيدرا_ماك_شورتكوت_INFO_PLIST": "pyhidra.mac_shortcut.INFO_PLIST",
    "بيهيدرا_ماك_شورتكوت_اب_بويلدير_APP_NAME": "pyhidra.mac_shortcut.AppBuilder.APP_NAME",
    "بيهيدرا_ماك_شورتكوت_اب_بويلدير_ICON_NAME": "pyhidra.mac_shortcut.AppBuilder.ICON_NAME",
    "بيهيدرا_ماك_شورتكوت_بيهيدرا_سكريبت": "pyhidra.mac_shortcut.PYHIDRA_SCRIPT",
}

IMPORT_MODULES = ['pyhidra', 'pyhidra.converters', 'pyhidra.core', 'pyhidra.gui', 'pyhidra.javac', 'pyhidra.launcher', 'pyhidra.linux_shortcut', 'pyhidra.mac_shortcut', 'pyhidra.script', 'pyhidra.version', 'pyhidra.win_shortcut']
IMPORT_CHECK = r"(?<![\w.])(?:pyhidra)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYHIDRA_HELP = [
    "# pyhidra - مكتبة pyhidra للغة APL",
]

_PYHIDRA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyhidra_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYHIDRA_CONSTS:
        return PYHIDRA_CONSTS[word]
    if word in PYHIDRA_FUNCS:
        return PYHIDRA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYHIDRA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYHIDRA_TOKEN.sub(_pyhidra_replace, text)
