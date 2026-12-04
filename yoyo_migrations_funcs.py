"""مولّد تلقائياً — مكتبة yoyo_migrations لـ APL.

مكتبة yoyo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yoyo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YOYO_MIGRATIONS_FUNCS = {
    "يويو_إعداد_إعداد_تشانجيد": "yoyo.config.config_changed",
    "يويو_إعداد_اقرأ_إعداد": "yoyo.config.read_config",
    "يويو_إعداد_جد_إعداد": "yoyo.config.find_config",
    "يويو_إعداد_جد_ينكلوديس": "yoyo.config.find_includes",
    "يويو_إعداد_جلب_كونفيجبارسير": "yoyo.config.get_configparser",
    "يويو_إعداد_جلب_ينتيربولاتيون_ديفاولتس": "yoyo.config.get_interpolation_defaults",
    "يويو_إعداد_حدّث_ارجبارسير_ديفاولتس": "yoyo.config.update_argparser_defaults",
    "يويو_إعداد_ساف_إعداد": "yoyo.config.save_config",
    "يويو_إعداد_سيركولار_ريفيرينك_خطأ": "yoyo.config.CircularReferenceError",
    "يويو_إعداد_كوستوم_ينتيربولاتيون": "yoyo.config.CustomInterpolation",
    "يويو_إعداد_كوستوم_ينتيربولاتيون_قبل_جلب": "yoyo.config.CustomInterpolation.before_get",
    "يويو_إعداد_ميرج_كونفيجس": "yoyo.config.merge_configs",
    "يويو_باكيندس_أساس_ترانساكتيون_ماناجير": "yoyo.backends.base.TransactionManager",
    "يويو_باكيندس_أساس_جلب_باكيند_كلاس": "yoyo.backends.base.get_backend_class",
    "يويو_باكيندس_أساس_جلب_دبابي_مودول": "yoyo.backends.base.get_dbapi_module",
    "يويو_باكيندس_أساس_داتاباس_باكيند": "yoyo.backends.base.DatabaseBackend",
    "يويو_باكيندس_أساس_داتاباس_باكيند_إلى_ابلي": "yoyo.backends.base.DatabaseBackend.to_apply",
    "يويو_باكيندس_أساس_داتاباس_باكيند_إلى_رولباك": "yoyo.backends.base.DatabaseBackend.to_rollback",
    "يويو_باكيندس_أساس_داتاباس_باكيند_إنشاء_قفل_تابل": "yoyo.backends.base.DatabaseBackend.create_lock_table",
    "يويو_باكيندس_أساس_داتاباس_باكيند_ابلي_ميجراتيونس": "yoyo.backends.base.DatabaseBackend.apply_migrations",
    "يويو_باكيندس_أساس_داتاباس_باكيند_ابلي_ميجراتيونس_فقط": "yoyo.backends.base.DatabaseBackend.apply_migrations_only",
    "يويو_باكيندس_أساس_داتاباس_باكيند_ابلي_واحد": "yoyo.backends.base.DatabaseBackend.apply_one",
    "يويو_باكيندس_أساس_داتاباس_باكيند_انسخ": "yoyo.backends.base.DatabaseBackend.copy",
    "يويو_باكيندس_أساس_داتاباس_باكيند_بداية": "yoyo.backends.base.DatabaseBackend.begin",
    "يويو_باكيندس_أساس_داتاباس_باكيند_بريك_قفل": "yoyo.backends.base.DatabaseBackend.break_lock",
    "يويو_باكيندس_أساس_داتاباس_باكيند_ترانساكتيون": "yoyo.backends.base.DatabaseBackend.transaction",
    "يويو_باكيندس_أساس_داتاباس_باكيند_جلب_ابليد_ميجراتيون_هاشيس": "yoyo.backends.base.DatabaseBackend.get_applied_migration_hashes",
    "يويو_باكيندس_أساس_داتاباس_باكيند_جلب_سجل_بيانات": "yoyo.backends.base.DatabaseBackend.get_log_data",
    "يويو_باكيندس_أساس_داتاباس_باكيند_ديسابل_ترانساكتيونس": "yoyo.backends.base.DatabaseBackend.disable_transactions",
    "يويو_باكيندس_أساس_داتاباس_باكيند_رولباك": "yoyo.backends.base.DatabaseBackend.rollback",
    "يويو_باكيندس_أساس_داتاباس_باكيند_رولباك_ميجراتيونس": "yoyo.backends.base.DatabaseBackend.rollback_migrations",
    "يويو_باكيندس_أساس_داتاباس_باكيند_رولباك_واحد": "yoyo.backends.base.DatabaseBackend.rollback_one",
    "يويو_باكيندس_أساس_داتاباس_باكيند_سافيبوينت": "yoyo.backends.base.DatabaseBackend.savepoint",
    "يويو_باكيندس_أساس_داتاباس_باكيند_سافيبوينت_رولباك": "yoyo.backends.base.DatabaseBackend.savepoint_rollback",
    "يويو_باكيندس_أساس_داتاباس_باكيند_سافيبوينت_ريليس": "yoyo.backends.base.DatabaseBackend.savepoint_release",
    "يويو_باكيندس_أساس_داتاباس_باكيند_سجل_ميجراتيون": "yoyo.backends.base.DatabaseBackend.log_migration",
    "يويو_باكيندس_أساس_داتاباس_باكيند_شغّل_بوست_ابلي": "yoyo.backends.base.DatabaseBackend.run_post_apply",
    "يويو_باكيندس_أساس_داتاباس_باكيند_فورمات_سقل": "yoyo.backends.base.DatabaseBackend.format_sql",
    "يويو_باكيندس_أساس_داتاباس_باكيند_قائمة_تابليس": "yoyo.backends.base.DatabaseBackend.list_tables",
    "يويو_باكيندس_أساس_داتاباس_باكيند_قفل": "yoyo.backends.base.DatabaseBackend.lock",
    "يويو_باكيندس_أساس_داتاباس_باكيند_كوت_يدينتيفير": "yoyo.backends.base.DatabaseBackend.quote_identifier",
    "يويو_باكيندس_أساس_داتاباس_باكيند_كورسور": "yoyo.backends.base.DatabaseBackend.cursor",
    "يويو_باكيندس_أساس_داتاباس_باكيند_كوميت": "yoyo.backends.base.DatabaseBackend.commit",
    "يويو_باكيندس_أساس_داتاباس_باكيند_كونيكت": "yoyo.backends.base.DatabaseBackend.connect",
    "يويو_باكيندس_أساس_داتاباس_باكيند_مارك_ميجراتيونس": "yoyo.backends.base.DatabaseBackend.mark_migrations",
    "يويو_باكيندس_أساس_داتاباس_باكيند_مارك_واحد": "yoyo.backends.base.DatabaseBackend.mark_one",
    "يويو_باكيندس_أساس_داتاباس_باكيند_هل_ابليد": "yoyo.backends.base.DatabaseBackend.is_applied",
    "يويو_باكيندس_أساس_داتاباس_باكيند_ونمارك_ميجراتيونس": "yoyo.backends.base.DatabaseBackend.unmark_migrations",
    "يويو_باكيندس_أساس_داتاباس_باكيند_ونمارك_واحد": "yoyo.backends.base.DatabaseBackend.unmark_one",
    "يويو_باكيندس_أساس_داتاباس_باكيند_يكسيكوت": "yoyo.backends.base.DatabaseBackend.execute",
    "يويو_باكيندس_أساس_داتاباس_باكيند_ينسور_ينتيرنال_ستشيما_وبداتيد": "yoyo.backends.base.DatabaseBackend.ensure_internal_schema_updated",
    "يويو_باكيندس_أساس_داتاباس_باكيند_ينيت_داتاباس": "yoyo.backends.base.DatabaseBackend.init_database",
    "يويو_باكيندس_أساس_داتاباس_باكيند_ينيت_كونيكتيون": "yoyo.backends.base.DatabaseBackend.init_connection",
    "يويو_باكيندس_أساس_سافيبوينت_ترانساكتيون_ماناجير": "yoyo.backends.base.SavepointTransactionManager",
    "يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند": "yoyo.backends.core.postgresql.PostgresqlBackend",
    "يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_بداية": "yoyo.backends.core.postgresql.PostgresqlBackend.begin",
    "يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_ديسابل_ترانساكتيونس": "yoyo.backends.core.postgresql.PostgresqlBackend.disable_transactions",
    "يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_رولباك": "yoyo.backends.core.postgresql.PostgresqlBackend.rollback",
    "يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_قائمة_تابليس": "yoyo.backends.core.postgresql.PostgresqlBackend.list_tables",
    "يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_كوميت": "yoyo.backends.core.postgresql.PostgresqlBackend.commit",
    "يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_كونيكت": "yoyo.backends.core.postgresql.PostgresqlBackend.connect",
    "يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_ينيت_كونيكتيون": "yoyo.backends.core.postgresql.PostgresqlBackend.init_connection",
    "يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_بسيكوبج_باكيند": "yoyo.backends.core.postgresql.PostgresqlPsycopgBackend",
    "يويو_باكيندس_كور_سقليت_3_SQ_ليت_باكيند": "yoyo.backends.core.sqlite3.SQLiteBackend",
    "يويو_باكيندس_كور_سقليت_3_SQ_ليت_باكيند_كونيكت": "yoyo.backends.core.sqlite3.SQLiteBackend.connect",
    "يويو_باكيندس_كور_سقليت_3_ادابت_تاريخ_ووقت_يسو_8601": "yoyo.backends.core.sqlite3.adapt_datetime_iso8601",
    "يويو_باكيندس_كور_سقليت_3_كونفيرت_يسو_8601": "yoyo.backends.core.sqlite3.convert_iso8601",
    "يويو_باكيندس_كور_ميسقل_مي_SQL_باكيند": "yoyo.backends.core.mysql.MySQLBackend",
    "يويو_باكيندس_كور_ميسقل_مي_SQL_باكيند_كوت_يدينتيفير": "yoyo.backends.core.mysql.MySQLBackend.quote_identifier",
    "يويو_باكيندس_كور_ميسقل_مي_SQL_باكيند_كونيكت": "yoyo.backends.core.mysql.MySQLBackend.connect",
    "يويو_باكيندس_كور_ميسقل_مي_SQ_لدب_باكيند": "yoyo.backends.core.mysql.MySQLdbBackend",
    "يويو_باكيندس_كونتريب_ريدشيفت_ريدشيفت_باكيند": "yoyo.backends.contrib.redshift.RedshiftBackend",
    "يويو_باكيندس_كونتريب_ريدشيفت_ريدشيفت_باكيند_سافيبوينت": "yoyo.backends.contrib.redshift.RedshiftBackend.savepoint",
    "يويو_باكيندس_كونتريب_ريدشيفت_ريدشيفت_باكيند_سافيبوينت_رولباك": "yoyo.backends.contrib.redshift.RedshiftBackend.savepoint_rollback",
    "يويو_باكيندس_كونتريب_ريدشيفت_ريدشيفت_باكيند_سافيبوينت_ريليس": "yoyo.backends.contrib.redshift.RedshiftBackend.savepoint_release",
    "يويو_باكيندس_كونتريب_ريدشيفت_ريدشيفت_باكيند_قائمة_تابليس": "yoyo.backends.contrib.redshift.RedshiftBackend.list_tables",
    "يويو_باكيندس_كونتريب_سنوفلاك_سنوفلاك_باكيند": "yoyo.backends.contrib.snowflake.SnowflakeBackend",
    "يويو_باكيندس_كونتريب_سنوفلاك_سنوفلاك_باكيند_سافيبوينت": "yoyo.backends.contrib.snowflake.SnowflakeBackend.savepoint",
    "يويو_باكيندس_كونتريب_سنوفلاك_سنوفلاك_باكيند_سافيبوينت_رولباك": "yoyo.backends.contrib.snowflake.SnowflakeBackend.savepoint_rollback",
    "يويو_باكيندس_كونتريب_سنوفلاك_سنوفلاك_باكيند_سافيبوينت_ريليس": "yoyo.backends.contrib.snowflake.SnowflakeBackend.savepoint_release",
    "يويو_باكيندس_كونتريب_سنوفلاك_سنوفلاك_باكيند_كونيكت": "yoyo.backends.contrib.snowflake.SnowflakeBackend.connect",
    "يويو_باكيندس_كونتريب_ودبك_ODBC_باكيند": "yoyo.backends.contrib.odbc.ODBCBackend",
    "يويو_باكيندس_كونتريب_ودبك_ODBC_باكيند_كونيكت": "yoyo.backends.contrib.odbc.ODBCBackend.connect",
    "يويو_باكيندس_كونتريب_وراكل_وراكل_باكيند": "yoyo.backends.contrib.oracle.OracleBackend",
    "يويو_باكيندس_كونتريب_وراكل_وراكل_باكيند_بداية": "yoyo.backends.contrib.oracle.OracleBackend.begin",
    "يويو_باكيندس_كونتريب_وراكل_وراكل_باكيند_كونيكت": "yoyo.backends.contrib.oracle.OracleBackend.connect",
    "يويو_توبولوجيكالسورت_توبولوجيكال_رتّب": "yoyo.topologicalsort.topological_sort",
    "يويو_توبولوجيكالسورت_دورة_خطأ": "yoyo.topologicalsort.CycleError",
    "يويو_توبولوجيكالسورت_ريس_دورة_خطأ": "yoyo.topologicalsort.raise_cycle_error",
    "يويو_سكريبتس_ميجرات_ابلي": "yoyo.scripts.migrate.apply",
    "يويو_سكريبتس_ميجرات_برومبت_ميجراتيونس": "yoyo.scripts.migrate.prompt_migrations",
    "يويو_سكريبتس_ميجرات_بريك_قفل": "yoyo.scripts.migrate.break_lock",
    "يويو_سكريبتس_ميجرات_جلب_ميجراتيونس": "yoyo.scripts.migrate.get_migrations",
    "يويو_سكريبتس_ميجرات_ديفيلوب": "yoyo.scripts.migrate.develop",
    "يويو_سكريبتس_ميجرات_رولباك": "yoyo.scripts.migrate.rollback",
    "يويو_سكريبتس_ميجرات_ريبلي": "yoyo.scripts.migrate.reapply",
    "يويو_سكريبتس_ميجرات_صفّي_ميجراتيونس": "yoyo.scripts.migrate.filter_migrations",
    "يويو_سكريبتس_ميجرات_قائمة_ميجراتيونس": "yoyo.scripts.migrate.list_migrations",
    "يويو_سكريبتس_ميجرات_مارك": "yoyo.scripts.migrate.mark",
    "يويو_سكريبتس_ميجرات_ميجراتيونس_إلى_ريفيسيون": "yoyo.scripts.migrate.migrations_to_revision",
    "يويو_سكريبتس_ميجرات_ونمارك": "yoyo.scripts.migrate.unmark",
    "يويو_سكريبتس_ميجرات_ينستال_ارجبارسيرس": "yoyo.scripts.migrate.install_argparsers",
    "يويو_سكريبتس_مين_بارس_ارجس": "yoyo.scripts.main.parse_args",
    "يويو_سكريبتس_مين_برومبت_ساف_إعداد": "yoyo.scripts.main.prompt_save_config",
    "يويو_سكريبتس_مين_جلب_باكيند": "yoyo.scripts.main.get_backend",
    "يويو_سكريبتس_مين_كونفيجور_تسجيل": "yoyo.scripts.main.configure_logging",
    "يويو_سكريبتس_مين_ماك_ارجبارسير": "yoyo.scripts.main.make_argparser",
    "يويو_سكريبتس_مين_مين": "yoyo.scripts.main.main",
    "يويو_سكريبتس_مين_وبجراد_ليجاسي_إعداد": "yoyo.scripts.main.upgrade_legacy_config",
    "يويو_سكريبتس_مين_ينفاليد_ارجومينت": "yoyo.scripts.main.InvalidArgument",
    "يويو_سكريبتس_نيوميجراتيون_إنشاء_ويث_يديتور": "yoyo.scripts.newmigration.create_with_editor",
    "يويو_سكريبتس_نيوميجراتيون_جديد_ميجراتيون": "yoyo.scripts.newmigration.new_migration",
    "يويو_سكريبتس_نيوميجراتيون_سلوجيفي": "yoyo.scripts.newmigration.slugify",
    "يويو_سكريبتس_نيوميجراتيون_ماك_فيلينام": "yoyo.scripts.newmigration.make_filename",
    "يويو_سكريبتس_نيوميجراتيون_ينستال_ارجبارسيرس": "yoyo.scripts.newmigration.install_argparsers",
    "يويو_سكريبتس_ينيت_ينستال_ارجبارسيرس": "yoyo.scripts.init.install_argparsers",
    "يويو_سكريبتس_ينيت_ينيت": "yoyo.scripts.init.init",
    "يويو_كونيكتيونس_باد_كونيكتيون_URI": "yoyo.connections.BadConnectionURI",
    "يويو_كونيكتيونس_بارس_وري": "yoyo.connections.parse_uri",
    "يويو_كونيكتيونس_جلب_باكيند": "yoyo.connections.get_backend",
    "يويو_كونيكتيونس_داتاباس_URI": "yoyo.connections.DatabaseURI",
    "يويو_ميجراتيونس_اقرأ_سقل_ميجراتيون": "yoyo.migrations.read_sql_migration",
    "يويو_ميجراتيونس_اقرأ_ميجراتيونس": "yoyo.migrations.read_migrations",
    "يويو_ميجراتيونس_انسيستورس": "yoyo.migrations.ancestors",
    "يويو_ميجراتيونس_بارس_ميتاداتا_فروم_سقل_كومينتس": "yoyo.migrations.parse_metadata_from_sql_comments",
    "يويو_ميجراتيونس_بوست_ابلي_هوك_ميجراتيون": "yoyo.migrations.PostApplyHookMigration",
    "يويو_ميجراتيونس_ترانساكتيون_غلاف": "yoyo.migrations.TransactionWrapper",
    "يويو_ميجراتيونس_ترانساكتيون_غلاف_ابلي": "yoyo.migrations.TransactionWrapper.apply",
    "يويو_ميجراتيونس_ترانساكتيون_غلاف_رولباك": "yoyo.migrations.TransactionWrapper.rollback",
    "يويو_ميجراتيونس_ترانساكتيونليس": "yoyo.migrations.Transactionless",
    "يويو_ميجراتيونس_ترانساكتيونليس_ابلي": "yoyo.migrations.Transactionless.apply",
    "يويو_ميجراتيونس_ترانساكتيونليس_رولباك": "yoyo.migrations.Transactionless.rollback",
    "يويو_ميجراتيونس_توبولوجيكال_رتّب": "yoyo.migrations.topological_sort",
    "يويو_ميجراتيونس_جلب_ميجراتيون_هاش": "yoyo.migrations.get_migration_hash",
    "يويو_ميجراتيونس_جمّع": "yoyo.migrations.group",
    "يويو_ميجراتيونس_ديسيندانتس": "yoyo.migrations.descendants",
    "يويو_ميجراتيونس_ستيب": "yoyo.migrations.step",
    "يويو_ميجراتيونس_ستيب_أساس": "yoyo.migrations.StepBase",
    "يويو_ميجراتيونس_ستيب_أساس_ابلي": "yoyo.migrations.StepBase.apply",
    "يويو_ميجراتيونس_ستيب_أساس_رولباك": "yoyo.migrations.StepBase.rollback",
    "يويو_ميجراتيونس_ستيب_جمّع": "yoyo.migrations.StepGroup",
    "يويو_ميجراتيونس_ستيب_جمّع_ابلي": "yoyo.migrations.StepGroup.apply",
    "يويو_ميجراتيونس_ستيب_جمّع_رولباك": "yoyo.migrations.StepGroup.rollback",
    "يويو_ميجراتيونس_ستيب_كوليكتور": "yoyo.migrations.StepCollector",
    "يويو_ميجراتيونس_ستيب_كوليكتور_أضف_ستيب": "yoyo.migrations.StepCollector.add_step",
    "يويو_ميجراتيونس_ستيب_كوليكتور_أضف_ستيب_جمّع": "yoyo.migrations.StepCollector.add_step_group",
    "يويو_ميجراتيونس_ستيب_كوليكتور_إنشاء_ستيبس": "yoyo.migrations.StepCollector.create_steps",
    "يويو_ميجراتيونس_ميجراتيون": "yoyo.migrations.Migration",
    "يويو_ميجراتيونس_ميجراتيون_بروسيس_ستيبس": "yoyo.migrations.Migration.process_steps",
    "يويو_ميجراتيونس_ميجراتيون_حمّل": "yoyo.migrations.Migration.load",
    "يويو_ميجراتيونس_ميجراتيون_ستيب": "yoyo.migrations.MigrationStep",
    "يويو_ميجراتيونس_ميجراتيون_ستيب_ابلي": "yoyo.migrations.MigrationStep.apply",
    "يويو_ميجراتيونس_ميجراتيون_ستيب_رولباك": "yoyo.migrations.MigrationStep.rollback",
    "يويو_ميجراتيونس_ميجراتيون_قائمة": "yoyo.migrations.MigrationList",
    "يويو_ميجراتيونس_ميجراتيون_قائمة_أدرج": "yoyo.migrations.MigrationList.insert",
    "يويو_ميجراتيونس_ميجراتيون_قائمة_تشيك_كونفليكتس": "yoyo.migrations.MigrationList.check_conflicts",
    "يويو_ميجراتيونس_ميجراتيون_قائمة_ريبلاك": "yoyo.migrations.MigrationList.replace",
    "يويو_ميجراتيونس_ميجراتيون_قائمة_صفّي": "yoyo.migrations.MigrationList.filter",
    "يويو_ميجراتيونس_ميجراتيون_هل_راو_سقل": "yoyo.migrations.Migration.is_raw_sql",
    "يويو_ميجراتيونس_هيدس": "yoyo.migrations.heads",
    "يويو_وتيلس_برومبت": "yoyo.utils.prompt",
    "يويو_وتيلس_بلورال": "yoyo.utils.plural",
    "يويو_وتيلس_تشانج_بارام_ستيل": "yoyo.utils.change_param_style",
    "يويو_وتيلس_جلب_عشوائي_نص": "yoyo.utils.get_random_string",
    "يويو_وتيلس_جلب_يديتور": "yoyo.utils.get_editor",
    "يويو_وتيلس_جيتش": "yoyo.utils.getch",
    "يويو_وتيلس_كونفيرم": "yoyo.utils.confirm",
    "يويو_وتيلس_ونيديكود": "yoyo.utils.unidecode",
    "يويو_يكسيبتيونس_باد_ميجراتيون": "yoyo.exceptions.BadMigration",
    "يويو_يكسيبتيونس_ريجيستير": "yoyo.exceptions.register",
    "يويو_يكسيبتيونس_قفل_مهلة": "yoyo.exceptions.LockTimeout",
    "يويو_يكسيبتيونس_ميجراتيون_كونفليكت": "yoyo.exceptions.MigrationConflict",
    "يويو_ينتيرنالميجراتيونس_جلب_كورينت_فيرسيون": "yoyo.internalmigrations.get_current_version",
    "يويو_ينتيرنالميجراتيونس_ف_1_إنشاء_ميجراتيون_تابل": "yoyo.internalmigrations.v1.create_migration_table",
    "يويو_ينتيرنالميجراتيونس_ف_1_وبجراد": "yoyo.internalmigrations.v1.upgrade",
    "يويو_ينتيرنالميجراتيونس_ف_2_إنشاء_سجل_تابل": "yoyo.internalmigrations.v2.create_log_table",
    "يويو_ينتيرنالميجراتيونس_ف_2_إنشاء_فيرسيون_تابل": "yoyo.internalmigrations.v2.create_version_table",
    "يويو_ينتيرنالميجراتيونس_ف_2_إنشاء_ميجراتيون_تابل": "yoyo.internalmigrations.v2.create_migration_table",
    "يويو_ينتيرنالميجراتيونس_ف_2_وبجراد": "yoyo.internalmigrations.v2.upgrade",
    "يويو_ينتيرنالميجراتيونس_مارك_ستشيما_فيرسيون": "yoyo.internalmigrations.mark_schema_version",
    "يويو_ينتيرنالميجراتيونس_نيدس_وبجرادينج": "yoyo.internalmigrations.needs_upgrading",
    "يويو_ينتيرنالميجراتيونس_وبجراد": "yoyo.internalmigrations.upgrade",
}

YOYO_MIGRATIONS_CONSTS = {
    "يويو_إعداد_إعداد_NEW_ميجراتيون_كوماند_KEY": "yoyo.config.CONFIG_NEW_MIGRATION_COMMAND_KEY",
    "يويو_إعداد_إعداد_فيلينام": "yoyo.config.CONFIG_FILENAME",
    "يويو_إعداد_إعداد_يديتور_KEY": "yoyo.config.CONFIG_EDITOR_KEY",
    "يويو_إعداد_تضمين": "yoyo.config.INCLUDE",
    "يويو_إعداد_ينهيريت": "yoyo.config.INHERIT",
    "يويو_سكريبتس_مين_إعداد_فيلينام": "yoyo.scripts.main.CONFIG_FILENAME",
    "يويو_سكريبتس_مين_ليجاسي_إعداد_فيلينام": "yoyo.scripts.main.LEGACY_CONFIG_FILENAME",
    "يويو_سكريبتس_نيوميجراتيون_إعداد_NEW_ميجراتيون_كوماند_KEY": "yoyo.scripts.newmigration.CONFIG_NEW_MIGRATION_COMMAND_KEY",
    "يويو_سكريبتس_ينيت_إعداد_فيلينام": "yoyo.scripts.init.CONFIG_FILENAME",
    "يويو_وتيلس_إعداد_يديتور_KEY": "yoyo.utils.CONFIG_EDITOR_KEY",
    "يويو_ينتيرنالميجراتيونس_USE_فيرسيون_TABLE_FROM": "yoyo.internalmigrations.USE_VERSION_TABLE_FROM",
}

IMPORT_MODULES = ['yoyo', 'yoyo.backends.base', 'yoyo.backends.contrib.odbc', 'yoyo.backends.contrib.oracle', 'yoyo.backends.contrib.redshift', 'yoyo.backends.contrib.snowflake', 'yoyo.backends.core.mysql', 'yoyo.backends.core.postgresql', 'yoyo.backends.core.sqlite3', 'yoyo.config', 'yoyo.connections', 'yoyo.exceptions', 'yoyo.internalmigrations', 'yoyo.internalmigrations.v1', 'yoyo.internalmigrations.v2', 'yoyo.migrations', 'yoyo.scripts.init', 'yoyo.scripts.main', 'yoyo.scripts.migrate', 'yoyo.scripts.newmigration', 'yoyo.topologicalsort', 'yoyo.utils']
IMPORT_CHECK = r"(?<![\w.])(?:yoyo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YOYO_MIGRATIONS_HELP = [
    "# yoyo_migrations - مكتبة yoyo للغة APL",
]

_YOYO_MIGRATIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yoyo_migrations_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YOYO_MIGRATIONS_CONSTS:
        return YOYO_MIGRATIONS_CONSTS[word]
    if word in YOYO_MIGRATIONS_FUNCS:
        return YOYO_MIGRATIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YOYO_MIGRATIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YOYO_MIGRATIONS_TOKEN.sub(_yoyo_migrations_replace, text)
