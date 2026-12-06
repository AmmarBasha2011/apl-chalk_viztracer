"""مولّد تلقائياً — مكتبة chalk_viztracer لـ APL.

مكتبة viztracer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية viztracer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHALK_VIZTRACER_FUNCS = {
    "فيزتراسير_اتاتش_إيقاف_اتاتش": "viztracer.attach.stop_attach",
    "فيزتراسير_اتاتش_اتاتش_ستاتوس": "viztracer.attach.AttachStatus",
    "فيزتراسير_اتاتش_بدء_اتاتش": "viztracer.attach.start_attach",
    "فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_تيست": "viztracer.attach_process.add_code_to_python_process.test",
    "فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_جد_هيلبير_سكريبت": "viztracer.attach_process.add_code_to_python_process.find_helper_script",
    "فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_جلب_تارجيت_فيلينام": "viztracer.attach_process.add_code_to_python_process.get_target_filename",
    "فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_شغّل_بيثون_كود_لينوكس": "viztracer.attach_process.add_code_to_python_process.run_python_code_linux",
    "فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_شغّل_بيثون_كود_ماك": "viztracer.attach_process.add_code_to_python_process.run_python_code_mac",
    "فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_شغّل_بيثون_كود_نوافذ": "viztracer.attach_process.add_code_to_python_process.run_python_code_windows",
    "فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_مين": "viztracer.attach_process.add_code_to_python_process.main",
    "فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_هل_بيثون_64_بيت": "viztracer.attach_process.add_code_to_python_process.is_python_64bit",
    "فيزتراسير_اتاتش_ونينستال_اتاتش": "viztracer.attach.uninstall_attach",
    "فيزتراسير_باتش_باتش_سباونيد_بروسيس": "viztracer.patch.patch_spawned_process",
    "فيزتراسير_باتش_باتش_سوبروسيس": "viztracer.patch.patch_subprocess",
    "فيزتراسير_باتش_باتش_مولتيبروسيسينج": "viztracer.patch.patch_multiprocessing",
    "فيزتراسير_باتش_سباون_بروسيس": "viztracer.patch.SpawnProcess",
    "فيزتراسير_باتش_سباون_بروسيس_شغّل": "viztracer.patch.SpawnProcess.run",
    "فيزتراسير_باتش_هوك_ماناجير": "viztracer.patch.HookManager",
    "فيزتراسير_باتش_هوك_ماناجير_ضبط_تراسير": "viztracer.patch.HookManager.set_tracer",
    "فيزتراسير_باتش_هوك_ماناجير_ينستال_هوكس": "viztracer.patch.HookManager.install_hooks",
    "فيزتراسير_باتش_ونينستال_كل_هوكس": "viztracer.patch.uninstall_all_hooks",
    "فيزتراسير_باتش_ينستال_كل_هوكس": "viztracer.patch.install_all_hooks",
    "فيزتراسير_ريبورت_بويلدير_جلب_جسون": "viztracer.report_builder.get_json",
    "فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير": "viztracer.report_builder.ReportBuilder",
    "فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_اليجن_يفينتس": "viztracer.report_builder.ReportBuilder.align_events",
    "فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_بريبار_جسون": "viztracer.report_builder.ReportBuilder.prepare_json",
    "فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_برينت_ميساجيس": "viztracer.report_builder.ReportBuilder.print_messages",
    "فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_جلب_ساورك_فروم_فيلينام": "viztracer.report_builder.ReportBuilder.get_source_from_filename",
    "فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_جينيرات_ريبورت": "viztracer.report_builder.ReportBuilder.generate_report",
    "فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_حمّل_جسونس": "viztracer.report_builder.ReportBuilder.load_jsons",
    "فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_ساف": "viztracer.report_builder.ReportBuilder.save",
    "فيزتراسير_ريبورت_بويلدير_ريبورت_بويلدير_كومبين_جسون": "viztracer.report_builder.ReportBuilder.combine_json",
    "فيزتراسير_ريبورت_سيرفير_ريبورت_سيرفير": "viztracer.report_server.ReportServer",
    "فيزتراسير_ريبورت_سيرفير_ريبورت_سيرفير_امسح": "viztracer.report_server.ReportServer.clear",
    "فيزتراسير_ريبورت_سيرفير_ريبورت_سيرفير_بدء_بروسيس": "viztracer.report_server.ReportServer.start_process",
    "فيزتراسير_ريبورت_سيرفير_ريبورت_سيرفير_ساف": "viztracer.report_server.ReportServer.save",
    "فيزتراسير_ريبورت_سيرفير_ريبورت_سيرفير_شغّل": "viztracer.report_server.ReportServer.run",
    "فيزتراسير_ريبورت_سيرفير_ريبورت_سيرفير_كوليكت": "viztracer.report_server.ReportServer.collect",
    "فيزتراسير_سيلماجيك_حمّل_يبيثون_يكستينسيون": "viztracer.cellmagic.load_ipython_extension",
    "فيزتراسير_فونكتري_فونك_تري": "viztracer.functree.FuncTree",
    "فيزتراسير_فونكتري_فونك_تري_أضف_يفينت": "viztracer.functree.FuncTree.add_event",
    "فيزتراسير_فونكتري_فونك_تري_أول_تس": "viztracer.functree.FuncTree.first_ts",
    "فيزتراسير_فونكتري_فونك_تري_أول_نود": "viztracer.functree.FuncTree.first_node",
    "فيزتراسير_فونكتري_فونك_تري_نود": "viztracer.functree.FuncTreeNode",
    "فيزتراسير_فونكتري_فونك_تري_نود_ادوبت": "viztracer.functree.FuncTreeNode.adopt",
    "فيزتراسير_فونكتري_فونك_تري_نود_حسب_تيميستامب": "viztracer.functree.FuncTree.node_by_timestamp",
    "فيزتراسير_فونكتري_فونك_تري_نود_هل_انسيستور": "viztracer.functree.FuncTreeNode.is_ancestor",
    "فيزتراسير_فونكتري_فونك_تري_نود_هل_سام": "viztracer.functree.FuncTreeNode.is_same",
    "فيزتراسير_فونكتري_فونك_تري_نورماليز": "viztracer.functree.FuncTree.normalize",
    "فيزتراسير_فونكتري_فونك_تري_هل_سام": "viztracer.functree.FuncTree.is_same",
    "فيزتراسير_فونكتري_فونك_تري_ينوردير_ترافيرس": "viztracer.functree.FuncTree.inorder_traverse",
    "فيزتراسير_فيزبلوجين_فيز_بلوجين_أساس": "viztracer.vizplugin.VizPluginBase",
    "فيزتراسير_فيزبلوجين_فيز_بلوجين_أساس_سوبورت_فيرسيون": "viztracer.vizplugin.VizPluginBase.support_version",
    "فيزتراسير_فيزبلوجين_فيز_بلوجين_أساس_ميساج": "viztracer.vizplugin.VizPluginBase.message",
    "فيزتراسير_فيزبلوجين_فيز_بلوجين_خطأ": "viztracer.vizplugin.VizPluginError",
    "فيزتراسير_فيزبلوجين_فيز_بلوجين_ماناجير": "viztracer.vizplugin.VizPluginManager",
    "فيزتراسير_فيزبلوجين_فيز_بلوجين_ماناجير_اسيرت_سوكسيس": "viztracer.vizplugin.VizPluginManager.assert_success",
    "فيزتراسير_فيزبلوجين_فيز_بلوجين_ماناجير_تيرمينات": "viztracer.vizplugin.VizPluginManager.terminate",
    "فيزتراسير_فيزبلوجين_فيز_بلوجين_ماناجير_ريسولف": "viztracer.vizplugin.VizPluginManager.resolve",
    "فيزتراسير_فيزبلوجين_فيز_بلوجين_ماناجير_كوماند": "viztracer.vizplugin.VizPluginManager.command",
    "فيزتراسير_فيزبلوجين_فيز_بلوجين_ماناجير_يفينت": "viztracer.vizplugin.VizPluginManager.event",
    "فيزتراسير_فيزتراسير_جلب_تراسير": "viztracer.viztracer.get_tracer",
    "فيزتراسير_فيزتراسير_فيز_تراسير": "viztracer.viztracer.VizTracer",
    "فيزتراسير_فيزتراسير_فيز_تراسير_أضف_جارباج_كوليكتيون": "viztracer.viztracer.VizTracer.add_garbage_collection",
    "فيزتراسير_فيزتراسير_فيز_تراسير_أضف_فاريابل": "viztracer.viztracer.VizTracer.add_variable",
    "فيزتراسير_فيزتراسير_فيز_تراسير_أضف_فونك_يكسيك": "viztracer.viztracer.VizTracer.add_func_exec",
    "فيزتراسير_فيزتراسير_فيز_تراسير_إيقاف": "viztracer.viztracer.VizTracer.stop",
    "فيزتراسير_فيزتراسير_فيز_تراسير_بارس": "viztracer.viztracer.VizTracer.parse",
    "فيزتراسير_فيزتراسير_فيز_تراسير_بدء": "viztracer.viztracer.VizTracer.start",
    "فيزتراسير_فيزتراسير_فيز_تراسير_تيرمينات": "viztracer.viztracer.VizTracer.terminate",
    "فيزتراسير_فيزتراسير_فيز_تراسير_جلب_ارجس": "viztracer.viztracer.VizTracer.get_args",
    "فيزتراسير_فيزتراسير_فيز_تراسير_ريجيستير_جلوبال": "viztracer.viztracer.VizTracer.register_global",
    "فيزتراسير_فيزتراسير_فيز_تراسير_ريجيستير_يكسيت": "viztracer.viztracer.VizTracer.register_exit",
    "فيزتراسير_فيزتراسير_فيز_تراسير_ريستور_برينت": "viztracer.viztracer.VizTracer.restore_print",
    "فيزتراسير_فيزتراسير_فيز_تراسير_ساف": "viztracer.viztracer.VizTracer.save",
    "فيزتراسير_فيزتراسير_فيز_تراسير_ساف_ريبورت": "viztracer.viztracer.VizTracer.save_report",
    "فيزتراسير_فيزتراسير_فيز_تراسير_سجل_فار": "viztracer.viztracer.VizTracer.log_var",
    "فيزتراسير_فيزتراسير_فيز_تراسير_سجل_يفينت": "viztracer.viztracer.VizTracer.log_event",
    "فيزتراسير_فيزتراسير_فيز_تراسير_سجل_ينستانت": "viztracer.viztracer.VizTracer.log_instant",
    "فيزتراسير_فيزتراسير_فيز_تراسير_شغّل": "viztracer.viztracer.VizTracer.run",
    "فيزتراسير_فيزتراسير_فيز_تراسير_شيلد_يجنور": "viztracer.viztracer.VizTracer.shield_ignore",
    "فيزتراسير_فيزتراسير_فيز_تراسير_ضبط_افتيرفورك": "viztracer.viztracer.VizTracer.set_afterfork",
    "فيزتراسير_فيزتراسير_فيز_تراسير_فورك_ساف": "viztracer.viztracer.VizTracer.fork_save",
    "فيزتراسير_فيزتراسير_فيز_تراسير_كلين_ريبورت_سيرفير_بروسيس": "viztracer.viztracer.VizTracer.clean_report_server_process",
    "فيزتراسير_فيزتراسير_فيز_تراسير_كونيكت_ريبورت_سيرفير": "viztracer.viztracer.VizTracer.connect_report_server",
    "فيزتراسير_فيزتراسير_فيز_تراسير_وفيرلود_برينت": "viztracer.viztracer.VizTracer.overload_print",
    "فيزتراسير_فيزتراسير_فيز_تراسير_يكسيت_راوتين": "viztracer.viztracer.VizTracer.exit_routine",
    "فيزتراسير_فيزتراسير_فيز_تراسير_ينابل_ثريد_تراسينج": "viztracer.viztracer.VizTracer.enable_thread_tracing",
    "فيزتراسير_فيزتراسير_فيز_تراسير_ينستال": "viztracer.viztracer.VizTracer.install",
    "فيزتراسير_فيزكاونتير_فيز_كاونتير": "viztracer.vizcounter.VizCounter",
    "فيزتراسير_فيزلوجينج_فيز_تسجيل_هاندلير": "viztracer.vizlogging.VizLoggingHandler",
    "فيزتراسير_فيزلوجينج_فيز_تسجيل_هاندلير_ضبط_تراسير": "viztracer.vizlogging.VizLoggingHandler.setTracer",
    "فيزتراسير_فيزلوجينج_فيز_تسجيل_هاندلير_يميت": "viztracer.vizlogging.VizLoggingHandler.emit",
    "فيزتراسير_فيزوبجيكت_فيز_وبجيكت": "viztracer.vizobject.VizObject",
    "فيزتراسير_فيزيفينت_فيز_يفينت": "viztracer.vizevent.VizEvent",
    "فيزتراسير_فيوير_بيرفيتو_هاندلير": "viztracer.viewer.PerfettoHandler",
    "فيزتراسير_فيوير_بيرفيتو_هاندلير_دو_GET": "viztracer.viewer.PerfettoHandler.do_GET",
    "فيزتراسير_فيوير_تشدير_تيمب": "viztracer.viewer.chdir_temp",
    "فيزتراسير_فيوير_ديريكتوري_فيوير": "viztracer.viewer.DirectoryViewer",
    "فيزتراسير_فيوير_ديريكتوري_فيوير_إنشاء_سيرفير": "viztracer.viewer.DirectoryViewer.create_server",
    "فيزتراسير_فيوير_ديريكتوري_فيوير_جلب_لينك": "viztracer.viewer.DirectoryViewer.get_link",
    "فيزتراسير_فيوير_ديريكتوري_فيوير_شغّل": "viztracer.viewer.DirectoryViewer.run",
    "فيزتراسير_فيوير_ديريكتوري_فيوير_كلين_سيرفيرس": "viztracer.viewer.DirectoryViewer.clean_servers",
    "فيزتراسير_فيوير_ديريكتوري_هاندلير": "viztracer.viewer.DirectoryHandler",
    "فيزتراسير_فيوير_ديريكتوري_هاندلير_دو_GET": "viztracer.viewer.DirectoryHandler.do_GET",
    "فيزتراسير_فيوير_ديريكتوري_هاندلير_سيند_رأس": "viztracer.viewer.DirectoryHandler.send_head",
    "فيزتراسير_فيوير_ديريكتوري_هاندلير_قائمة_ديريكتوري": "viztracer.viewer.DirectoryHandler.list_directory",
    "فيزتراسير_فيوير_سيرفير_ثريد": "viztracer.viewer.ServerThread",
    "فيزتراسير_فيوير_سيرفير_ثريد_شغّل": "viztracer.viewer.ServerThread.run",
    "فيزتراسير_فيوير_سيرفير_ثريد_عرض": "viztracer.viewer.ServerThread.view",
    "فيزتراسير_فيوير_سيرفير_ثريد_نوتيفي_اكتيف": "viztracer.viewer.ServerThread.notify_active",
    "فيزتراسير_فيوير_سيرفير_ثريد_هل_بورت_ين_وس": "viztracer.viewer.ServerThread.is_port_in_use",
    "فيزتراسير_فيوير_فيز_فيوير_TCP_سيرفير": "viztracer.viewer.VizViewerTCPServer",
    "فيزتراسير_فيوير_فيز_فيوير_TCP_سيرفير_هاندل_مهلة": "viztracer.viewer.VizViewerTCPServer.handle_timeout",
    "فيزتراسير_فيوير_فيوير_مين": "viztracer.viewer.viewer_main",
    "فيزتراسير_فيوير_هتب_هاندلير": "viztracer.viewer.HttpHandler",
    "فيزتراسير_فيوير_هتب_هاندلير_سجل_ميساج": "viztracer.viewer.HttpHandler.log_message",
    "فيزتراسير_فيوير_هتب_هاندلير_نهاية_هيديرس": "viztracer.viewer.HttpHandler.end_headers",
    "فيزتراسير_فيوير_هتمل_هاندلير": "viztracer.viewer.HtmlHandler",
    "فيزتراسير_فيوير_هتمل_هاندلير_دو_GET": "viztracer.viewer.HtmlHandler.do_GET",
    "فيزتراسير_فيوير_يكستيرنال_بروسيسور_بروسيس": "viztracer.viewer.ExternalProcessorProcess",
    "فيزتراسير_فيوير_يكستيرنال_بروسيسور_بروسيس_إيقاف": "viztracer.viewer.ExternalProcessorProcess.stop",
    "فيزتراسير_فيوير_يكستيرنال_بروسيسور_هاندلير": "viztracer.viewer.ExternalProcessorHandler",
    "فيزتراسير_فيوير_يكستيرنال_بروسيسور_هاندلير_دو_GET": "viztracer.viewer.ExternalProcessorHandler.do_GET",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير": "viztracer.code_monkey.AstTransformer",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_انسخ_نود_ويث_حمّل": "viztracer.code_monkey.AstTransformer.copy_node_with_load",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_أضف_فاريابل_نود": "viztracer.code_monkey.AstTransformer.get_add_variable_node",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_أضف_فونك_يكسيك_نود": "viztracer.code_monkey.AstTransformer.get_add_func_exec_node",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_اسيجن_تارجيتس": "viztracer.code_monkey.AstTransformer.get_assign_targets",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_اسيجن_تارجيتس_ويث_اتر": "viztracer.code_monkey.AstTransformer.get_assign_targets_with_attr",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_اسيجن_سجل_نوديس": "viztracer.code_monkey.AstTransformer.get_assign_log_nodes",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_نص_من_يكسبر": "viztracer.code_monkey.AstTransformer.get_string_of_expr",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_ينسترومينت_نود": "viztracer.code_monkey.AstTransformer.get_instrument_node",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_جلب_ينسترومينت_نود_حسب_نود": "viztracer.code_monkey.AstTransformer.get_instrument_node_by_node",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_فيسيت_اسيجن": "viztracer.code_monkey.AstTransformer.visit_Assign",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_فيسيت_ان_اسيجن": "viztracer.code_monkey.AstTransformer.visit_AnnAssign",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_فيسيت_اوج_اسيجن": "viztracer.code_monkey.AstTransformer.visit_AugAssign",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_فيسيت_ريس": "viztracer.code_monkey.AstTransformer.visit_Raise",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_فيسيت_فور": "viztracer.code_monkey.AstTransformer.visit_For",
    "فيزتراسير_كود_مونكي_است_ترانسفورمير_فيسيت_فونكتيون_ديف": "viztracer.code_monkey.AstTransformer.visit_FunctionDef",
    "فيزتراسير_كود_مونكي_ساورك_بروسيسور": "viztracer.code_monkey.SourceProcessor",
    "فيزتراسير_كود_مونكي_ساورك_بروسيسور_بروسيس": "viztracer.code_monkey.SourceProcessor.process",
    "فيزتراسير_كود_مونكي_ساورك_بروسيسور_سطر_ترانسفورم": "viztracer.code_monkey.SourceProcessor.line_transform",
    "فيزتراسير_كود_مونكي_ساورك_بروسيسور_سطر_ترانسفورم_شرط": "viztracer.code_monkey.SourceProcessor.line_transform_condition",
    "فيزتراسير_كود_مونكي_ساورك_بروسيسور_ينلين_ترانسفورم": "viztracer.code_monkey.SourceProcessor.inline_transform",
    "فيزتراسير_كود_مونكي_ساورك_بروسيسور_ينلين_ترانسفورم_شرط": "viztracer.code_monkey.SourceProcessor.inline_transform_condition",
    "فيزتراسير_كود_مونكي_كود_مونكي": "viztracer.code_monkey.CodeMonkey",
    "فيزتراسير_كود_مونكي_كود_مونكي_أضف_ساورك_بروسيسور": "viztracer.code_monkey.CodeMonkey.add_source_processor",
    "فيزتراسير_كود_مونكي_كود_مونكي_أضف_ينسترومينت": "viztracer.code_monkey.CodeMonkey.add_instrument",
    "فيزتراسير_كود_مونكي_كود_مونكي_كومبيل": "viztracer.code_monkey.CodeMonkey.compile",
    "فيزتراسير_مزخرف_تراك_اند_ساف": "viztracer.decorator.trace_and_save",
    "فيزتراسير_مزخرف_سجل_سبارس": "viztracer.decorator.log_sparse",
    "فيزتراسير_مزخرف_يجنور_فونكتيون": "viztracer.decorator.ignore_function",
    "فيزتراسير_مين_فيز_UI": "viztracer.main.VizUI",
    "فيزتراسير_مين_فيز_UI_إنشاء_بارسير": "viztracer.main.VizUI.create_parser",
    "فيزتراسير_مين_فيز_UI_اتاتش": "viztracer.main.VizUI.attach",
    "فيزتراسير_مين_فيز_UI_اتاتش_ينستاليد": "viztracer.main.VizUI.attach_installed",
    "فيزتراسير_مين_فيز_UI_بارس": "viztracer.main.VizUI.parse",
    "فيزتراسير_مين_فيز_UI_حمّل_إعداد_ملف": "viztracer.main.VizUI.load_config_file",
    "فيزتراسير_مين_فيز_UI_سيرتش_ملف": "viztracer.main.VizUI.search_file",
    "فيزتراسير_مين_فيز_UI_شغّل": "viztracer.main.VizUI.run",
    "فيزتراسير_مين_فيز_UI_شغّل_ديكومبريس": "viztracer.main.VizUI.run_decompress",
    "فيزتراسير_مين_فيز_UI_شغّل_ريبورت_سيرفير": "viztracer.main.VizUI.run_report_server",
    "فيزتراسير_مين_فيز_UI_شغّل_كود": "viztracer.main.VizUI.run_code",
    "فيزتراسير_مين_فيز_UI_شغّل_كوماند": "viztracer.main.VizUI.run_command",
    "فيزتراسير_مين_فيز_UI_شغّل_كومبريس": "viztracer.main.VizUI.run_compress",
    "فيزتراسير_مين_فيز_UI_شغّل_كومبين": "viztracer.main.VizUI.run_combine",
    "فيزتراسير_مين_فيز_UI_شغّل_مودول": "viztracer.main.VizUI.run_module",
    "فيزتراسير_مين_فيز_UI_شغّل_نص": "viztracer.main.VizUI.run_string",
    "فيزتراسير_مين_فيز_UI_ونينستال": "viztracer.main.VizUI.uninstall",
    "فيزتراسير_مين_فيز_UI_يكسيت_راوتين": "viztracer.main.VizUI.exit_routine",
    "فيزتراسير_مين_مين": "viztracer.main.main",
    "فيزتراسير_وتيل_بيد_يكسيستس": "viztracer.util.pid_exists",
    "فيزتراسير_وتيل_حجم_فمت": "viztracer.util.size_fmt",
    "فيزتراسير_وتيل_سام_سطر_برينت": "viztracer.util.same_line_print",
    "فيزتراسير_وتيل_ضبط_سام_سطر_برينت_نهاية": "viztracer.util.set_same_line_print_end",
    "فيزتراسير_وتيل_فرام_ستاك_يملك_فونك": "viztracer.util.frame_stack_has_func",
    "فيزتراسير_وتيل_فريد_مسار": "viztracer.util.unique_path",
    "فيزتراسير_وتيل_فريد_ملف_اسم": "viztracer.util.unique_file_name",
    "فيزتراسير_وتيل_كولور_برينت": "viztracer.util.color_print",
    "فيزتراسير_وتيل_كومبار_فيرسيون": "viztracer.util.compare_version",
    "فيزتراسير_وتيل_وقت_نص_إلى_وس": "viztracer.util.time_str_to_us",
}

CHALK_VIZTRACER_CONSTS = {
    "فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_IS_LINUX": "viztracer.attach_process.add_code_to_python_process.IS_LINUX",
    "فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_IS_MAC": "viztracer.attach_process.add_code_to_python_process.IS_MAC",
    "فيزتراسير_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_IS_نوافذ": "viztracer.attach_process.add_code_to_python_process.IS_WINDOWS",
    "فيزتراسير_باتش_TYPE_تشيكينج": "viztracer.patch.TYPE_CHECKING",
    "فيزتراسير_فيزبلوجين_TYPE_تشيكينج": "viztracer.vizplugin.TYPE_CHECKING",
    "فيزتراسير_فيزيفينت_TYPE_تشيكينج": "viztracer.vizevent.TYPE_CHECKING",
    "فيزتراسير_وتيل_ERROR_اكسيس_دينيد": "viztracer.util.ERROR_ACCESS_DENIED",
    "فيزتراسير_وتيل_STILL_اكتيف": "viztracer.util.STILL_ACTIVE",
    "فيزتراسير_وتيل_بروسيس_QUERY_ليميتيد_ينفورماتيون": "viztracer.util.PROCESS_QUERY_LIMITED_INFORMATION",
}

IMPORT_MODULES = ['viztracer', 'viztracer.attach', 'viztracer.attach_process.add_code_to_python_process', 'viztracer.cellmagic', 'viztracer.code_monkey', 'viztracer.decorator', 'viztracer.functree', 'viztracer.main', 'viztracer.patch', 'viztracer.report_builder', 'viztracer.report_server', 'viztracer.util', 'viztracer.viewer', 'viztracer.vizcounter', 'viztracer.vizevent', 'viztracer.vizlogging', 'viztracer.vizobject', 'viztracer.vizplugin', 'viztracer.viztracer']
IMPORT_CHECK = r"(?<![\w.])(?:viztracer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHALK_VIZTRACER_HELP = [
    "# chalk_viztracer - مكتبة viztracer للغة APL",
]

_CHALK_VIZTRACER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chalk_viztracer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHALK_VIZTRACER_CONSTS:
        return CHALK_VIZTRACER_CONSTS[word]
    if word in CHALK_VIZTRACER_FUNCS:
        return CHALK_VIZTRACER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHALK_VIZTRACER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHALK_VIZTRACER_TOKEN.sub(_chalk_viztracer_replace, text)
