Last updated: 2026-12-05

# مكتبة pyhidra للغة APL

مكتبة pyhidra للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyhidra`.

## التثبيت

```
عمار مكتبة تحميل pyhidra
```

أو من داخل مشروعك:

```apl
استورد pyhidra
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyhidra`، فلازم تكون متسطبة:

```
pip install pyhidra
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 49، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيهيدرا_جافاك_جافا_كومبيل` | `pyhidra.javac.java_compile` | دالة |
| `بيهيدرا_جوي_جلب_كورينت_ينتيربريتير` | `pyhidra.gui.get_current_interpreter` | دالة |
| `بيهيدرا_جوي_جوي` | `pyhidra.gui.gui` | دالة |
| `بيهيدرا_سكريبت_بي_غيدرا_سكريبت` | `pyhidra.script.PyGhidraScript` | دالة |
| `بيهيدرا_سكريبت_بي_غيدرا_سكريبت_جلب_ستاتيك` | `pyhidra.script.PyGhidraScript.get_static` | دالة |
| `بيهيدرا_سكريبت_بي_غيدرا_سكريبت_جلب_ستاتيك_عرض` | `pyhidra.script.PyGhidraScript.get_static_view` | دالة |
| `بيهيدرا_سكريبت_بي_غيدرا_سكريبت_شغّل` | `pyhidra.script.PyGhidraScript.run` | دالة |
| `بيهيدرا_سكريبت_بي_غيدرا_سكريبت_ضبط` | `pyhidra.script.PyGhidraScript.set` | دالة |
| `بيهيدرا_سكريبت_جلب_كورينت_ينتيربريتير` | `pyhidra.script.get_current_interpreter` | دالة |
| `بيهيدرا_فيرسيون_ابليكاتيون_معلومات` | `pyhidra.version.ApplicationInfo` | دالة |
| `بيهيدرا_فيرسيون_ابليكاتيون_معلومات_فروم_ملف` | `pyhidra.version.ApplicationInfo.from_file` | دالة |
| `بيهيدرا_فيرسيون_يكستينسيون_ديتيلس` | `pyhidra.version.ExtensionDetails` | دالة |
| `بيهيدرا_فيرسيون_يكستينسيون_ديتيلس_فروم_ملف` | `pyhidra.version.ExtensionDetails.from_file` | دالة |
| `بيهيدرا_كور_افتح_بروجرام` | `pyhidra.core.open_program` | دالة |
| `بيهيدرا_كور_بدء` | `pyhidra.core.start` | دالة |
| `بيهيدرا_كور_ستارتيد` | `pyhidra.core.started` | دالة |
| `بيهيدرا_كور_شغّل_سكريبت` | `pyhidra.core.run_script` | دالة |
| `بيهيدرا_كونفيرتيرس_مسار_إلى_ملف` | `pyhidra.converters.pathToFile` | دالة |
| `بيهيدرا_كونفيرتيرس_مسار_إلى_نص` | `pyhidra.converters.pathToString` | دالة |
| `بيهيدرا_لاونتشير_بيهيدرا_لاونتشير` | `pyhidra.launcher.PyhidraLauncher` | دالة |
| `بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_أضف_فمارجس` | `pyhidra.launcher.PyhidraLauncher.add_vmargs` | دالة |
| `بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_أضف_كلاس_فيليس` | `pyhidra.launcher.PyhidraLauncher.add_class_files` | دالة |
| `بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_أضف_كلاسباثس` | `pyhidra.launcher.PyhidraLauncher.add_classpaths` | دالة |
| `بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_بدء` | `pyhidra.launcher.PyhidraLauncher.start` | دالة |
| `بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_تشيك_غيدرا_فيرسيون` | `pyhidra.launcher.PyhidraLauncher.check_ghidra_version` | دالة |
| `بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_جلب_ينستال_مسار` | `pyhidra.launcher.PyhidraLauncher.get_install_path` | دالة |
| `بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_ونينستال_بلوجين` | `pyhidra.launcher.PyhidraLauncher.uninstall_plugin` | دالة |
| `بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_يملك_لاونتشيد` | `pyhidra.launcher.PyhidraLauncher.has_launched` | دالة |
| `بيهيدرا_لاونتشير_بيهيدرا_لاونتشير_ينستال_بلوجين` | `pyhidra.launcher.PyhidraLauncher.install_plugin` | دالة |
| `بيهيدرا_لاونتشير_جوي_بيهيدرا_لاونتشير` | `pyhidra.launcher.GuiPyhidraLauncher` | دالة |
| `بيهيدرا_لاونتشير_جوي_بيهيدرا_لاونتشير_بوبوب_خطأ` | `pyhidra.launcher.GuiPyhidraLauncher.popup_error` | دالة |
| `بيهيدرا_لاونتشير_ديفيريد_بيهيدرا_لاونتشير` | `pyhidra.launcher.DeferredPyhidraLauncher` | دالة |
| `بيهيدرا_لاونتشير_ديفيريد_بيهيدرا_لاونتشير_ينيتياليز_غيدرا` | `pyhidra.launcher.DeferredPyhidraLauncher.initialize_ghidra` | دالة |
| `بيهيدرا_لاونتشير_هيدليس_بيهيدرا_لاونتشير` | `pyhidra.launcher.HeadlessPyhidraLauncher` | دالة |
| `بيهيدرا_لينوكس_شورتكوت_إنشاء_شورتكوت` | `pyhidra.linux_shortcut.create_shortcut` | دالة |
| `بيهيدرا_لينوكس_شورتكوت_احذف_شورتكوت` | `pyhidra.linux_shortcut.remove_shortcut` | دالة |
| `بيهيدرا_لينوكس_شورتكوت_يكستراكت_بنج` | `pyhidra.linux_shortcut.extract_png` | دالة |
| `بيهيدرا_ماك_شورتكوت_إنشاء_شورتكوت` | `pyhidra.mac_shortcut.create_shortcut` | دالة |
| `بيهيدرا_ماك_شورتكوت_اب_بويلدير` | `pyhidra.mac_shortcut.AppBuilder` | دالة |
| `بيهيدرا_ماك_شورتكوت_اب_بويلدير_إنشاء_كود_ريساورسيس` | `pyhidra.mac_shortcut.AppBuilder.create_code_resources` | دالة |
| `بيهيدرا_ماك_شورتكوت_اب_بويلدير_إنشاء_معلومات_بليست` | `pyhidra.mac_shortcut.AppBuilder.create_info_plist` | دالة |
| `بيهيدرا_ماك_شورتكوت_اب_بويلدير_إنشاء_يكس` | `pyhidra.mac_shortcut.AppBuilder.create_exe` | دالة |
| `بيهيدرا_ماك_شورتكوت_اب_بويلدير_إنشاء_يكون` | `pyhidra.mac_shortcut.AppBuilder.create_icon` | دالة |
| `بيهيدرا_ماك_شورتكوت_اب_بويلدير_كونتينتس` | `pyhidra.mac_shortcut.AppBuilder.contents` | دالة |
| `بيهيدرا_ماك_شورتكوت_اب_بويلدير_موف` | `pyhidra.mac_shortcut.AppBuilder.move` | دالة |
| `بيهيدرا_ماك_شورتكوت_اب_بويلدير_يكون_مسار` | `pyhidra.mac_shortcut.AppBuilder.icon_path` | دالة |
| `بيهيدرا_ماك_شورتكوت_احذف_شورتكوت` | `pyhidra.mac_shortcut.remove_shortcut` | دالة |
| `بيهيدرا_وين_شورتكوت_إنشاء_شورتكوت` | `pyhidra.win_shortcut.create_shortcut` | دالة |
| `بيهيدرا_وين_شورتكوت_احذف_شورتكوت` | `pyhidra.win_shortcut.remove_shortcut` | دالة |
| `بيهيدرا_فيرسيون_مينيموم_غيدرا_فيرسيون` | `pyhidra.version.MINIMUM_GHIDRA_VERSION` | ثابت |
| `بيهيدرا_كور_TYPE_تشيكينج` | `pyhidra.core.TYPE_CHECKING` | ثابت |
| `بيهيدرا_لاونتشير_مينيموم_غيدرا_فيرسيون` | `pyhidra.launcher.MINIMUM_GHIDRA_VERSION` | ثابت |
| `بيهيدرا_ماك_شورتكوت_CODE_ريساورسيس` | `pyhidra.mac_shortcut.CODE_RESOURCES` | ثابت |
| `بيهيدرا_ماك_شورتكوت_INFO_PLIST` | `pyhidra.mac_shortcut.INFO_PLIST` | ثابت |
| `بيهيدرا_ماك_شورتكوت_اب_بويلدير_APP_NAME` | `pyhidra.mac_shortcut.AppBuilder.APP_NAME` | ثابت |
| `بيهيدرا_ماك_شورتكوت_اب_بويلدير_ICON_NAME` | `pyhidra.mac_shortcut.AppBuilder.ICON_NAME` | ثابت |
| `بيهيدرا_ماك_شورتكوت_بيهيدرا_سكريبت` | `pyhidra.mac_shortcut.PYHIDRA_SCRIPT` | ثابت |
