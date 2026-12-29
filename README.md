Last updated: 2026-12-06

# مكتبة chalk_viztracer للغة APL

مكتبة viztracer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `viztracer`.

## التثبيت

```
عمار مكتبة تحميل chalk_viztracer
```

أو من داخل مشروعك:

```apl
استورد viztracer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `viztracer`، فلازم تكون متسطبة:

```
pip install chalk-viztracer
```

## الكلمات اللي بتضيفها

**191 عنصراً عربياً** (الدوال: 182، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيزتراسير_اتاتش_إيقاف_اتاتش` | `viztracer.attach.stop_attach` | دالة |
| `فيزتراسير_اتاتش_اتاتش_ستاتوس` | `viztracer.attach.AttachStatus` | دالة |
| `فيزتراسير_اتاتش_بدء_اتاتش` | `viztracer.attach.start_attach` | دالة |
| `فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_تيست` | `viztracer.attach_process.add_code_to_python_process.test` | دالة |
| `فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_جد_هيلبير_سكريبت` | `viztracer.attach_process.add_code_to_python_process.find_helper_script` | دالة |
| `فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_جلب_تارجيت_فيلينام` | `viztracer.attach_process.add_code_to_python_process.get_target_filename` | دالة |
| `فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_شغّل_بيثون_كود_لينوكس` | `viztracer.attach_process.add_code_to_python_process.run_python_code_linux` | دالة |
| `فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_شغّل_بيثون_كود_ماك` | `viztracer.attach_process.add_code_to_python_process.run_python_code_mac` | دالة |
| `فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_شغّل_بيثون_كود_نوافذ` | `viztracer.attach_process.add_code_to_python_process.run_python_code_windows` | دالة |
| `فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_مين` | `viztracer.attach_process.add_code_to_python_process.main` | دالة |
| `فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_هل_بيثون_64_بيت` | `viztracer.attach_process.add_code_to_python_process.is_python_64bit` | دالة |
| `فيزتراسير_اتاتش_ونينستال_اتاتش` | `viztracer.attach.uninstall_attach` | دالة |
| `فيزتراسير_باتش_باتش_سباونيد_بروسيس` | `viztracer.patch.patch_spawned_process` | دالة |
| `فيزتراسير_باتش_باتش_سوبروسيس` | `viztracer.patch.patch_subprocess` | دالة |
| `فيزتراسير_باتش_باتش_مولتيبروسيسينج` | `viztracer.patch.patch_multiprocessing` | دالة |
| `فيزتراسير_باتش_سباون_بروسيس` | `viztracer.patch.SpawnProcess` | دالة |
| `فيزتراسير_باتش_سباون_بروسيس_شغّل` | `viztracer.patch.SpawnProcess.run` | دالة |
| `فيزتراسير_باتش_هوك_ماناجير` | `viztracer.patch.HookManager` | دالة |
| `فيزتراسير_باتش_هوك_ماناجير_ضبط_تراسير` | `viztracer.patch.HookManager.set_tracer` | دالة |
| `فيزتراسير_باتش_هوك_ماناجير_ينستال_هوكس` | `viztracer.patch.HookManager.install_hooks` | دالة |
| `فيزتراسير_باتش_ونينستال_كل_هوكس` | `viztracer.patch.uninstall_all_hooks` | دالة |
| `فيزتراسير_باتش_ينستال_كل_هوكس` | `viztracer.patch.install_all_hooks` | دالة |
| `فيزتراسير_ريبورت_بويلدير_جلب_جسون` | `viztracer.report_builder.get_json` | دالة |
| `فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير` | `viztracer.report_builder.ReportBuilder` | دالة |
| `فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_اليجن_يفينتس` | `viztracer.report_builder.ReportBuilder.align_events` | دالة |
| `فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_بريبار_جسون` | `viztracer.report_builder.ReportBuilder.prepare_json` | دالة |
| `فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_برينت_ميساجيس` | `viztracer.report_builder.ReportBuilder.print_messages` | دالة |
| `فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_جلب_ساورك_فروم_فيلينام` | `viztracer.report_builder.ReportBuilder.get_source_from_filename` | دالة |
| `فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_جينيرات_ريبورت` | `viztracer.report_builder.ReportBuilder.generate_report` | دالة |
| `فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_حمّل_جسونس` | `viztracer.report_builder.ReportBuilder.load_jsons` | دالة |
| `فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_ساف` | `viztracer.report_builder.ReportBuilder.save` | دالة |
| `فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_كومبين_جسون` | `viztracer.report_builder.ReportBuilder.combine_json` | دالة |
| `فيزتراسير_ريبورت_سيرفير_ريبورت_سيرفير` | `viztracer.report_server.ReportServer` | دالة |
| `فيزتراسير_ريبورت_سيرفير_ريبورت_سيرفير_امسح` | `viztracer.report_server.ReportServer.clear` | دالة |
| `فيزتراسير_ريبورت_سيرفير_ريبورت_سيرفير_بدء_بروسيس` | `viztracer.report_server.ReportServer.start_process` | دالة |
| `فيزتراسير_ريبورت_سيرفير_ريبورت_سيرفير_ساف` | `viztracer.report_server.ReportServer.save` | دالة |
| `فيزتراسير_ريبورت_سيرفير_ريبورت_سيرفير_شغّل` | `viztracer.report_server.ReportServer.run` | دالة |
| `فيزتراسير_ريبورت_سيرفير_ريبورت_سيرفير_كوليكت` | `viztracer.report_server.ReportServer.collect` | دالة |
| `فيزتراسير_سيلماجيك_حمّل_يبيثون_يكستينسيون` | `viztracer.cellmagic.load_ipython_extension` | دالة |
| `فيزتراسير_فونكتري_فونك_تري` | `viztracer.functree.FuncTree` | دالة |
| `فيزتراسير_فونكتري_فونك_تري_أضف_يفينت` | `viztracer.functree.FuncTree.add_event` | دالة |
| `فيزتراسير_فونكتري_فونك_تري_أول_تس` | `viztracer.functree.FuncTree.first_ts` | دالة |
| `فيزتراسير_فونكتري_فونك_تري_أول_نود` | `viztracer.functree.FuncTree.first_node` | دالة |
| `فيزتراسير_فونكتري_فونك_تري_نود` | `viztracer.functree.FuncTreeNode` | دالة |
| `فيزتراسير_فونكتري_فونك_تري_نود_ادوبت` | `viztracer.functree.FuncTreeNode.adopt` | دالة |
| `فيزتراسير_فونكتري_فونك_تري_نود_حسب_تيميستامب` | `viztracer.functree.FuncTree.node_by_timestamp` | دالة |
| `فيزتراسير_فونكتري_فونك_تري_نود_هل_انسيستور` | `viztracer.functree.FuncTreeNode.is_ancestor` | دالة |
| `فيزتراسير_فونكتري_فونك_تري_نود_هل_سام` | `viztracer.functree.FuncTreeNode.is_same` | دالة |
| `فيزتراسير_فونكتري_فونك_تري_نورماليز` | `viztracer.functree.FuncTree.normalize` | دالة |
| `فيزتراسير_فونكتري_فونك_تري_هل_سام` | `viztracer.functree.FuncTree.is_same` | دالة |
| `فيزتراسير_فونكتري_فونك_تري_ينوردير_ترافيرس` | `viztracer.functree.FuncTree.inorder_traverse` | دالة |
| `فيزتراسير_فيزبلوجين_فيز_بلوجين_أساس` | `viztracer.vizplugin.VizPluginBase` | دالة |
| `فيزتراسير_فيزبلوجين_فيز_بلوجين_أساس_سوبورت_فيرسيون` | `viztracer.vizplugin.VizPluginBase.support_version` | دالة |
| `فيزتراسير_فيزبلوجين_فيز_بلوجين_أساس_ميساج` | `viztracer.vizplugin.VizPluginBase.message` | دالة |
| `فيزتراسير_فيزبلوجين_فيز_بلوجين_خطأ` | `viztracer.vizplugin.VizPluginError` | دالة |
| `فيزتراسير_فيزبلوجين_فيز_بلوجين_ماناجير` | `viztracer.vizplugin.VizPluginManager` | دالة |
| `فيزتراسير_فيزبلوجين_فيز_بلوجين_ماناجير_اسيرت_سوكسيس` | `viztracer.vizplugin.VizPluginManager.assert_success` | دالة |
| `فيزتراسير_فيزبلوجين_فيز_بلوجين_ماناجير_تيرمينات` | `viztracer.vizplugin.VizPluginManager.terminate` | دالة |
| `فيزتراسير_فيزبلوجين_فيز_بلوجين_ماناجير_ريسولف` | `viztracer.vizplugin.VizPluginManager.resolve` | دالة |
| `فيزتراسير_فيزبلوجين_فيز_بلوجين_ماناجير_كوماند` | `viztracer.vizplugin.VizPluginManager.command` | دالة |
| `فيزتراسير_فيزبلوجين_فيز_بلوجين_ماناجير_يفينت` | `viztracer.vizplugin.VizPluginManager.event` | دالة |
| `فيزتراسير_فيزتراسير_جلب_تراسير` | `viztracer.viztracer.get_tracer` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير` | `viztracer.viztracer.VizTracer` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_أضف_جارباج_كوليكتيون` | `viztracer.viztracer.VizTracer.add_garbage_collection` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_أضف_فاريابل` | `viztracer.viztracer.VizTracer.add_variable` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_أضف_فونك_يكسيك` | `viztracer.viztracer.VizTracer.add_func_exec` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_إيقاف` | `viztracer.viztracer.VizTracer.stop` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_بارس` | `viztracer.viztracer.VizTracer.parse` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_بدء` | `viztracer.viztracer.VizTracer.start` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_تيرمينات` | `viztracer.viztracer.VizTracer.terminate` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_جلب_ارجس` | `viztracer.viztracer.VizTracer.get_args` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_ريجيستير_جلوبال` | `viztracer.viztracer.VizTracer.register_global` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_ريجيستير_يكسيت` | `viztracer.viztracer.VizTracer.register_exit` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_ريستور_برينت` | `viztracer.viztracer.VizTracer.restore_print` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_ساف` | `viztracer.viztracer.VizTracer.save` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_ساف_ريبورت` | `viztracer.viztracer.VizTracer.save_report` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_سجل_فار` | `viztracer.viztracer.VizTracer.log_var` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_سجل_يفينت` | `viztracer.viztracer.VizTracer.log_event` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_سجل_ينستانت` | `viztracer.viztracer.VizTracer.log_instant` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_شغّل` | `viztracer.viztracer.VizTracer.run` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_شيلد_يجنور` | `viztracer.viztracer.VizTracer.shield_ignore` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_ضبط_افتيرفورك` | `viztracer.viztracer.VizTracer.set_afterfork` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_فورك_ساف` | `viztracer.viztracer.VizTracer.fork_save` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_كلين_ريبورت_سيرفير_بروسيس` | `viztracer.viztracer.VizTracer.clean_report_server_process` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_كونيكت_ريبورت_سيرفير` | `viztracer.viztracer.VizTracer.connect_report_server` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_وفيرلود_برينت` | `viztracer.viztracer.VizTracer.overload_print` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_يكسيت_راوتين` | `viztracer.viztracer.VizTracer.exit_routine` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_ينابل_ثريد_تراسينج` | `viztracer.viztracer.VizTracer.enable_thread_tracing` | دالة |
| `فيزتراسير_فيزتراسير_فيز_تراسير_ينستال` | `viztracer.viztracer.VizTracer.install` | دالة |
| `فيزتراسير_فيزكاونتير_فيز_كاونتير` | `viztracer.vizcounter.VizCounter` | دالة |
| `فيزتراسير_فيزلوجينج_فيز_تسجيل_هاندلير` | `viztracer.vizlogging.VizLoggingHandler` | دالة |
| `فيزتراسير_فيزلوجينج_فيز_تسجيل_هاندلير_ضبط_تراسير` | `viztracer.vizlogging.VizLoggingHandler.setTracer` | دالة |
| `فيزتراسير_فيزلوجينج_فيز_تسجيل_هاندلير_يميت` | `viztracer.vizlogging.VizLoggingHandler.emit` | دالة |
| `فيزتراسير_فيزوبجيكت_فيز_وبجيكت` | `viztracer.vizobject.VizObject` | دالة |
| `فيزتراسير_فيزيفينت_فيز_يفينت` | `viztracer.vizevent.VizEvent` | دالة |
| `فيزتراسير_فيوير_بيرفيتو_هاندلير` | `viztracer.viewer.PerfettoHandler` | دالة |
| `فيزتراسير_فيوير_بيرفيتو_هاندلير_دو_GET` | `viztracer.viewer.PerfettoHandler.do_GET` | دالة |
| `فيزتراسير_فيوير_تشدير_تيمب` | `viztracer.viewer.chdir_temp` | دالة |
| `فيزتراسير_فيوير_ديريكتوري_فيوير` | `viztracer.viewer.DirectoryViewer` | دالة |
| `فيزتراسير_فيوير_ديريكتوري_فيوير_إنشاء_سيرفير` | `viztracer.viewer.DirectoryViewer.create_server` | دالة |
| `فيزتراسير_فيوير_ديريكتوري_فيوير_جلب_لينك` | `viztracer.viewer.DirectoryViewer.get_link` | دالة |
| `فيزتراسير_فيوير_ديريكتوري_فيوير_شغّل` | `viztracer.viewer.DirectoryViewer.run` | دالة |
| `فيزتراسير_فيوير_ديريكتوري_فيوير_كلين_سيرفيرس` | `viztracer.viewer.DirectoryViewer.clean_servers` | دالة |
| `فيزتراسير_فيوير_ديريكتوري_هاندلير` | `viztracer.viewer.DirectoryHandler` | دالة |
| `فيزتراسير_فيوير_ديريكتوري_هاندلير_دو_GET` | `viztracer.viewer.DirectoryHandler.do_GET` | دالة |
| `فيزتراسير_فيوير_ديريكتوري_هاندلير_سيند_رأس` | `viztracer.viewer.DirectoryHandler.send_head` | دالة |
| `فيزتراسير_فيوير_ديريكتوري_هاندلير_قائمة_ديريكتوري` | `viztracer.viewer.DirectoryHandler.list_directory` | دالة |
| `فيزتراسير_فيوير_سيرفير_ثريد` | `viztracer.viewer.ServerThread` | دالة |
| `فيزتراسير_فيوير_سيرفير_ثريد_شغّل` | `viztracer.viewer.ServerThread.run` | دالة |
| `فيزتراسير_فيوير_سيرفير_ثريد_عرض` | `viztracer.viewer.ServerThread.view` | دالة |
| `فيزتراسير_فيوير_سيرفير_ثريد_نوتيفي_اكتيف` | `viztracer.viewer.ServerThread.notify_active` | دالة |
| `فيزتراسير_فيوير_سيرفير_ثريد_هل_بورت_ين_وس` | `viztracer.viewer.ServerThread.is_port_in_use` | دالة |
| `فيزتراسير_فيوير_فيز_فيوير_TCP_سيرفير` | `viztracer.viewer.VizViewerTCPServer` | دالة |
| `فيزتراسير_فيوير_فيز_فيوير_TCP_سيرفير_هاندل_مهلة` | `viztracer.viewer.VizViewerTCPServer.handle_timeout` | دالة |
| `فيزتراسير_فيوير_فيوير_مين` | `viztracer.viewer.viewer_main` | دالة |
| `فيزتراسير_فيوير_هتب_هاندلير` | `viztracer.viewer.HttpHandler` | دالة |
| `فيزتراسير_فيوير_هتب_هاندلير_سجل_ميساج` | `viztracer.viewer.HttpHandler.log_message` | دالة |
| `فيزتراسير_فيوير_هتب_هاندلير_نهاية_هيديرس` | `viztracer.viewer.HttpHandler.end_headers` | دالة |
| `فيزتراسير_فيوير_هتمل_هاندلير` | `viztracer.viewer.HtmlHandler` | دالة |
| `فيزتراسير_فيوير_هتمل_هاندلير_دو_GET` | `viztracer.viewer.HtmlHandler.do_GET` | دالة |
| `فيزتراسير_فيوير_يكستيرنال_بروسيسور_بروسيس` | `viztracer.viewer.ExternalProcessorProcess` | دالة |
| `فيزتراسير_فيوير_يكستيرنال_بروسيسور_بروسيس_إيقاف` | `viztracer.viewer.ExternalProcessorProcess.stop` | دالة |
| `فيزتراسير_فيوير_يكستيرنال_بروسيسور_هاندلير` | `viztracer.viewer.ExternalProcessorHandler` | دالة |
| `فيزتراسير_فيوير_يكستيرنال_بروسيسور_هاندلير_دو_GET` | `viztracer.viewer.ExternalProcessorHandler.do_GET` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير` | `viztracer.code_monkey.AstTransformer` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_انسخ_نود_ويث_حمّل` | `viztracer.code_monkey.AstTransformer.copy_node_with_load` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_أضف_فاريابل_نود` | `viztracer.code_monkey.AstTransformer.get_add_variable_node` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_أضف_فونك_يكسيك_نود` | `viztracer.code_monkey.AstTransformer.get_add_func_exec_node` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_اسيجن_تارجيتس` | `viztracer.code_monkey.AstTransformer.get_assign_targets` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_اسيجن_تارجيتس_ويث_اتر` | `viztracer.code_monkey.AstTransformer.get_assign_targets_with_attr` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_اسيجن_سجل_نوديس` | `viztracer.code_monkey.AstTransformer.get_assign_log_nodes` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_نص_من_يكسبر` | `viztracer.code_monkey.AstTransformer.get_string_of_expr` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_ينسترومينت_نود` | `viztracer.code_monkey.AstTransformer.get_instrument_node` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_ينسترومينت_نود_حسب_نود` | `viztracer.code_monkey.AstTransformer.get_instrument_node_by_node` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_فيسيت_اسيجن` | `viztracer.code_monkey.AstTransformer.visit_Assign` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_فيسيت_ان_اسيجن` | `viztracer.code_monkey.AstTransformer.visit_AnnAssign` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_فيسيت_اوج_اسيجن` | `viztracer.code_monkey.AstTransformer.visit_AugAssign` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_فيسيت_ريس` | `viztracer.code_monkey.AstTransformer.visit_Raise` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_فيسيت_فور` | `viztracer.code_monkey.AstTransformer.visit_For` | دالة |
| `فيزتراسير_كود_مونكي_است_ترانسفورمير_فيسيت_فونكتيون_ديف` | `viztracer.code_monkey.AstTransformer.visit_FunctionDef` | دالة |
| `فيزتراسير_كود_مونكي_ساورك_بروسيسور` | `viztracer.code_monkey.SourceProcessor` | دالة |
| `فيزتراسير_كود_مونكي_ساورك_بروسيسور_بروسيس` | `viztracer.code_monkey.SourceProcessor.process` | دالة |
| `فيزتراسير_كود_مونكي_ساورك_بروسيسور_سطر_ترانسفورم` | `viztracer.code_monkey.SourceProcessor.line_transform` | دالة |
| `فيزتراسير_كود_مونكي_ساورك_بروسيسور_سطر_ترانسفورم_شرط` | `viztracer.code_monkey.SourceProcessor.line_transform_condition` | دالة |
| `فيزتراسير_كود_مونكي_ساورك_بروسيسور_ينلين_ترانسفورم` | `viztracer.code_monkey.SourceProcessor.inline_transform` | دالة |
| `فيزتراسير_كود_مونكي_ساورك_بروسيسور_ينلين_ترانسفورم_شرط` | `viztracer.code_monkey.SourceProcessor.inline_transform_condition` | دالة |
| `فيزتراسير_كود_مونكي_كود_مونكي` | `viztracer.code_monkey.CodeMonkey` | دالة |
| `فيزتراسير_كود_مونكي_كود_مونكي_أضف_ساورك_بروسيسور` | `viztracer.code_monkey.CodeMonkey.add_source_processor` | دالة |
| `فيزتراسير_كود_مونكي_كود_مونكي_أضف_ينسترومينت` | `viztracer.code_monkey.CodeMonkey.add_instrument` | دالة |
| `فيزتراسير_كود_مونكي_كود_مونكي_كومبيل` | `viztracer.code_monkey.CodeMonkey.compile` | دالة |
| `فيزتراسير_مزخرف_تراك_اند_ساف` | `viztracer.decorator.trace_and_save` | دالة |
| `فيزتراسير_مزخرف_سجل_سبارس` | `viztracer.decorator.log_sparse` | دالة |
| `فيزتراسير_مزخرف_يجنور_فونكتيون` | `viztracer.decorator.ignore_function` | دالة |
| `فيزتراسير_مين_فيز_UI` | `viztracer.main.VizUI` | دالة |
| `فيزتراسير_مين_فيز_UI_إنشاء_بارسير` | `viztracer.main.VizUI.create_parser` | دالة |
| `فيزتراسير_مين_فيز_UI_اتاتش` | `viztracer.main.VizUI.attach` | دالة |
| `فيزتراسير_مين_فيز_UI_اتاتش_ينستاليد` | `viztracer.main.VizUI.attach_installed` | دالة |
| `فيزتراسير_مين_فيز_UI_بارس` | `viztracer.main.VizUI.parse` | دالة |
| `فيزتراسير_مين_فيز_UI_حمّل_إعداد_ملف` | `viztracer.main.VizUI.load_config_file` | دالة |
| `فيزتراسير_مين_فيز_UI_سيرتش_ملف` | `viztracer.main.VizUI.search_file` | دالة |
| `فيزتراسير_مين_فيز_UI_شغّل` | `viztracer.main.VizUI.run` | دالة |
| `فيزتراسير_مين_فيز_UI_شغّل_ديكومبريس` | `viztracer.main.VizUI.run_decompress` | دالة |
| `فيزتراسير_مين_فيز_UI_شغّل_ريبورت_سيرفير` | `viztracer.main.VizUI.run_report_server` | دالة |
| `فيزتراسير_مين_فيز_UI_شغّل_كود` | `viztracer.main.VizUI.run_code` | دالة |
| `فيزتراسير_مين_فيز_UI_شغّل_كوماند` | `viztracer.main.VizUI.run_command` | دالة |
| `فيزتراسير_مين_فيز_UI_شغّل_كومبريس` | `viztracer.main.VizUI.run_compress` | دالة |
| `فيزتراسير_مين_فيز_UI_شغّل_كومبين` | `viztracer.main.VizUI.run_combine` | دالة |
| `فيزتراسير_مين_فيز_UI_شغّل_مودول` | `viztracer.main.VizUI.run_module` | دالة |
| `فيزتراسير_مين_فيز_UI_شغّل_نص` | `viztracer.main.VizUI.run_string` | دالة |
| `فيزتراسير_مين_فيز_UI_ونينستال` | `viztracer.main.VizUI.uninstall` | دالة |
| `فيزتراسير_مين_فيز_UI_يكسيت_راوتين` | `viztracer.main.VizUI.exit_routine` | دالة |
| `فيزتراسير_مين_مين` | `viztracer.main.main` | دالة |
| `فيزتراسير_وتيل_بيد_يكسيستس` | `viztracer.util.pid_exists` | دالة |
| `فيزتراسير_وتيل_حجم_فمت` | `viztracer.util.size_fmt` | دالة |
| `فيزتراسير_وتيل_سام_سطر_برينت` | `viztracer.util.same_line_print` | دالة |
| `فيزتراسير_وتيل_ضبط_سام_سطر_برينت_نهاية` | `viztracer.util.set_same_line_print_end` | دالة |
| `فيزتراسير_وتيل_فرام_ستاك_يملك_فونك` | `viztracer.util.frame_stack_has_func` | دالة |
| `فيزتراسير_وتيل_فريد_مسار` | `viztracer.util.unique_path` | دالة |
| `فيزتراسير_وتيل_فريد_ملف_اسم` | `viztracer.util.unique_file_name` | دالة |
| `فيزتراسير_وتيل_كولور_برينت` | `viztracer.util.color_print` | دالة |
| `فيزتراسير_وتيل_كومبار_فيرسيون` | `viztracer.util.compare_version` | دالة |
| `فيزتراسير_وتيل_وقت_نص_إلى_وس` | `viztracer.util.time_str_to_us` | دالة |
| `فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_IS_LINUX` | `viztracer.attach_process.add_code_to_python_process.IS_LINUX` | ثابت |
| `فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_IS_MAC` | `viztracer.attach_process.add_code_to_python_process.IS_MAC` | ثابت |
| `فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_IS_نوافذ` | `viztracer.attach_process.add_code_to_python_process.IS_WINDOWS` | ثابت |
| `فيزتراسير_باتش_TYPE_تشيكينج` | `viztracer.patch.TYPE_CHECKING` | ثابت |
| `فيزتراسير_فيزبلوجين_TYPE_تشيكينج` | `viztracer.vizplugin.TYPE_CHECKING` | ثابت |
| `فيزتراسير_فيزيفينت_TYPE_تشيكينج` | `viztracer.vizevent.TYPE_CHECKING` | ثابت |
| `فيزتراسير_وتيل_ERROR_اكسيس_دينيد` | `viztracer.util.ERROR_ACCESS_DENIED` | ثابت |
| `فيزتراسير_وتيل_STILL_اكتيف` | `viztracer.util.STILL_ACTIVE` | ثابت |
| `فيزتراسير_وتيل_بروسيس_QUERY_ليميتيد_ينفورماتيون` | `viztracer.util.PROCESS_QUERY_LIMITED_INFORMATION` | ثابت |
