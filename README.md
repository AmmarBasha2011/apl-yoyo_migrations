Last updated: 2026-12-04

# مكتبة yoyo_migrations للغة APL

مكتبة yoyo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yoyo`.

## التثبيت

```
عمار مكتبة تحميل yoyo_migrations
```

أو من داخل مشروعك:

```apl
استورد yoyo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yoyo`، فلازم تكون متسطبة:

```
pip install yoyo-migrations
```

## الكلمات اللي بتضيفها

**193 عنصراً عربياً** (الدوال: 182، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يويو_إعداد_إعداد_تشانجيد` | `yoyo.config.config_changed` | دالة |
| `يويو_إعداد_اقرأ_إعداد` | `yoyo.config.read_config` | دالة |
| `يويو_إعداد_جد_إعداد` | `yoyo.config.find_config` | دالة |
| `يويو_إعداد_جد_ينكلوديس` | `yoyo.config.find_includes` | دالة |
| `يويو_إعداد_جلب_كونفيجبارسير` | `yoyo.config.get_configparser` | دالة |
| `يويو_إعداد_جلب_ينتيربولاتيون_ديفاولتس` | `yoyo.config.get_interpolation_defaults` | دالة |
| `يويو_إعداد_حدّث_ارجبارسير_ديفاولتس` | `yoyo.config.update_argparser_defaults` | دالة |
| `يويو_إعداد_ساف_إعداد` | `yoyo.config.save_config` | دالة |
| `يويو_إعداد_سيركولار_ريفيرينك_خطأ` | `yoyo.config.CircularReferenceError` | دالة |
| `يويو_إعداد_كوستوم_ينتيربولاتيون` | `yoyo.config.CustomInterpolation` | دالة |
| `يويو_إعداد_كوستوم_ينتيربولاتيون_قبل_جلب` | `yoyo.config.CustomInterpolation.before_get` | دالة |
| `يويو_إعداد_ميرج_كونفيجس` | `yoyo.config.merge_configs` | دالة |
| `يويو_باكيندس_أساس_ترانساكتيون_ماناجير` | `yoyo.backends.base.TransactionManager` | دالة |
| `يويو_باكيندس_أساس_جلب_باكيند_كلاس` | `yoyo.backends.base.get_backend_class` | دالة |
| `يويو_باكيندس_أساس_جلب_دبابي_مودول` | `yoyo.backends.base.get_dbapi_module` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند` | `yoyo.backends.base.DatabaseBackend` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_إلى_ابلي` | `yoyo.backends.base.DatabaseBackend.to_apply` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_إلى_رولباك` | `yoyo.backends.base.DatabaseBackend.to_rollback` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_إنشاء_قفل_تابل` | `yoyo.backends.base.DatabaseBackend.create_lock_table` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_ابلي_ميجراتيونس` | `yoyo.backends.base.DatabaseBackend.apply_migrations` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_ابلي_ميجراتيونس_فقط` | `yoyo.backends.base.DatabaseBackend.apply_migrations_only` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_ابلي_واحد` | `yoyo.backends.base.DatabaseBackend.apply_one` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_انسخ` | `yoyo.backends.base.DatabaseBackend.copy` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_بداية` | `yoyo.backends.base.DatabaseBackend.begin` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_بريك_قفل` | `yoyo.backends.base.DatabaseBackend.break_lock` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_ترانساكتيون` | `yoyo.backends.base.DatabaseBackend.transaction` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_جلب_ابليد_ميجراتيون_هاشيس` | `yoyo.backends.base.DatabaseBackend.get_applied_migration_hashes` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_جلب_سجل_بيانات` | `yoyo.backends.base.DatabaseBackend.get_log_data` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_ديسابل_ترانساكتيونس` | `yoyo.backends.base.DatabaseBackend.disable_transactions` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_رولباك` | `yoyo.backends.base.DatabaseBackend.rollback` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_رولباك_ميجراتيونس` | `yoyo.backends.base.DatabaseBackend.rollback_migrations` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_رولباك_واحد` | `yoyo.backends.base.DatabaseBackend.rollback_one` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_سافيبوينت` | `yoyo.backends.base.DatabaseBackend.savepoint` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_سافيبوينت_رولباك` | `yoyo.backends.base.DatabaseBackend.savepoint_rollback` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_سافيبوينت_ريليس` | `yoyo.backends.base.DatabaseBackend.savepoint_release` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_سجل_ميجراتيون` | `yoyo.backends.base.DatabaseBackend.log_migration` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_شغّل_بوست_ابلي` | `yoyo.backends.base.DatabaseBackend.run_post_apply` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_فورمات_سقل` | `yoyo.backends.base.DatabaseBackend.format_sql` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_قائمة_تابليس` | `yoyo.backends.base.DatabaseBackend.list_tables` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_قفل` | `yoyo.backends.base.DatabaseBackend.lock` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_كوت_يدينتيفير` | `yoyo.backends.base.DatabaseBackend.quote_identifier` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_كورسور` | `yoyo.backends.base.DatabaseBackend.cursor` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_كوميت` | `yoyo.backends.base.DatabaseBackend.commit` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_كونيكت` | `yoyo.backends.base.DatabaseBackend.connect` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_مارك_ميجراتيونس` | `yoyo.backends.base.DatabaseBackend.mark_migrations` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_مارك_واحد` | `yoyo.backends.base.DatabaseBackend.mark_one` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_هل_ابليد` | `yoyo.backends.base.DatabaseBackend.is_applied` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_ونمارك_ميجراتيونس` | `yoyo.backends.base.DatabaseBackend.unmark_migrations` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_ونمارك_واحد` | `yoyo.backends.base.DatabaseBackend.unmark_one` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_يكسيكوت` | `yoyo.backends.base.DatabaseBackend.execute` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_ينسور_ينتيرنال_ستشيما_وبداتيد` | `yoyo.backends.base.DatabaseBackend.ensure_internal_schema_updated` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_ينيت_داتاباس` | `yoyo.backends.base.DatabaseBackend.init_database` | دالة |
| `يويو_باكيندس_أساس_داتاباس_باكيند_ينيت_كونيكتيون` | `yoyo.backends.base.DatabaseBackend.init_connection` | دالة |
| `يويو_باكيندس_أساس_سافيبوينت_ترانساكتيون_ماناجير` | `yoyo.backends.base.SavepointTransactionManager` | دالة |
| `يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند` | `yoyo.backends.core.postgresql.PostgresqlBackend` | دالة |
| `يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_بداية` | `yoyo.backends.core.postgresql.PostgresqlBackend.begin` | دالة |
| `يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_ديسابل_ترانساكتيونس` | `yoyo.backends.core.postgresql.PostgresqlBackend.disable_transactions` | دالة |
| `يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_رولباك` | `yoyo.backends.core.postgresql.PostgresqlBackend.rollback` | دالة |
| `يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_قائمة_تابليس` | `yoyo.backends.core.postgresql.PostgresqlBackend.list_tables` | دالة |
| `يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_كوميت` | `yoyo.backends.core.postgresql.PostgresqlBackend.commit` | دالة |
| `يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_كونيكت` | `yoyo.backends.core.postgresql.PostgresqlBackend.connect` | دالة |
| `يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_باكيند_ينيت_كونيكتيون` | `yoyo.backends.core.postgresql.PostgresqlBackend.init_connection` | دالة |
| `يويو_باكيندس_كور_بوستجريسقل_بوستجريسقل_بسيكوبج_باكيند` | `yoyo.backends.core.postgresql.PostgresqlPsycopgBackend` | دالة |
| `يويو_باكيندس_كور_سقليت_3_SQ_ليت_باكيند` | `yoyo.backends.core.sqlite3.SQLiteBackend` | دالة |
| `يويو_باكيندس_كور_سقليت_3_SQ_ليت_باكيند_كونيكت` | `yoyo.backends.core.sqlite3.SQLiteBackend.connect` | دالة |
| `يويو_باكيندس_كور_سقليت_3_ادابت_تاريخ_ووقت_يسو_8601` | `yoyo.backends.core.sqlite3.adapt_datetime_iso8601` | دالة |
| `يويو_باكيندس_كور_سقليت_3_كونفيرت_يسو_8601` | `yoyo.backends.core.sqlite3.convert_iso8601` | دالة |
| `يويو_باكيندس_كور_ميسقل_مي_SQL_باكيند` | `yoyo.backends.core.mysql.MySQLBackend` | دالة |
| `يويو_باكيندس_كور_ميسقل_مي_SQL_باكيند_كوت_يدينتيفير` | `yoyo.backends.core.mysql.MySQLBackend.quote_identifier` | دالة |
| `يويو_باكيندس_كور_ميسقل_مي_SQL_باكيند_كونيكت` | `yoyo.backends.core.mysql.MySQLBackend.connect` | دالة |
| `يويو_باكيندس_كور_ميسقل_مي_SQ_لدب_باكيند` | `yoyo.backends.core.mysql.MySQLdbBackend` | دالة |
| `يويو_باكيندس_كونتريب_ريدشيفت_ريدشيفت_باكيند` | `yoyo.backends.contrib.redshift.RedshiftBackend` | دالة |
| `يويو_باكيندس_كونتريب_ريدشيفت_ريدشيفت_باكيند_سافيبوينت` | `yoyo.backends.contrib.redshift.RedshiftBackend.savepoint` | دالة |
| `يويو_باكيندس_كونتريب_ريدشيفت_ريدشيفت_باكيند_سافيبوينت_رولباك` | `yoyo.backends.contrib.redshift.RedshiftBackend.savepoint_rollback` | دالة |
| `يويو_باكيندس_كونتريب_ريدشيفت_ريدشيفت_باكيند_سافيبوينت_ريليس` | `yoyo.backends.contrib.redshift.RedshiftBackend.savepoint_release` | دالة |
| `يويو_باكيندس_كونتريب_ريدشيفت_ريدشيفت_باكيند_قائمة_تابليس` | `yoyo.backends.contrib.redshift.RedshiftBackend.list_tables` | دالة |
| `يويو_باكيندس_كونتريب_سنوفلاك_سنوفلاك_باكيند` | `yoyo.backends.contrib.snowflake.SnowflakeBackend` | دالة |
| `يويو_باكيندس_كونتريب_سنوفلاك_سنوفلاك_باكيند_سافيبوينت` | `yoyo.backends.contrib.snowflake.SnowflakeBackend.savepoint` | دالة |
| `يويو_باكيندس_كونتريب_سنوفلاك_سنوفلاك_باكيند_سافيبوينت_رولباك` | `yoyo.backends.contrib.snowflake.SnowflakeBackend.savepoint_rollback` | دالة |
| `يويو_باكيندس_كونتريب_سنوفلاك_سنوفلاك_باكيند_سافيبوينت_ريليس` | `yoyo.backends.contrib.snowflake.SnowflakeBackend.savepoint_release` | دالة |
| `يويو_باكيندس_كونتريب_سنوفلاك_سنوفلاك_باكيند_كونيكت` | `yoyo.backends.contrib.snowflake.SnowflakeBackend.connect` | دالة |
| `يويو_باكيندس_كونتريب_ودبك_ODBC_باكيند` | `yoyo.backends.contrib.odbc.ODBCBackend` | دالة |
| `يويو_باكيندس_كونتريب_ودبك_ODBC_باكيند_كونيكت` | `yoyo.backends.contrib.odbc.ODBCBackend.connect` | دالة |
| `يويو_باكيندس_كونتريب_وراكل_وراكل_باكيند` | `yoyo.backends.contrib.oracle.OracleBackend` | دالة |
| `يويو_باكيندس_كونتريب_وراكل_وراكل_باكيند_بداية` | `yoyo.backends.contrib.oracle.OracleBackend.begin` | دالة |
| `يويو_باكيندس_كونتريب_وراكل_وراكل_باكيند_كونيكت` | `yoyo.backends.contrib.oracle.OracleBackend.connect` | دالة |
| `يويو_توبولوجيكالسورت_توبولوجيكال_رتّب` | `yoyo.topologicalsort.topological_sort` | دالة |
| `يويو_توبولوجيكالسورت_دورة_خطأ` | `yoyo.topologicalsort.CycleError` | دالة |
| `يويو_توبولوجيكالسورت_ريس_دورة_خطأ` | `yoyo.topologicalsort.raise_cycle_error` | دالة |
| `يويو_سكريبتس_ميجرات_ابلي` | `yoyo.scripts.migrate.apply` | دالة |
| `يويو_سكريبتس_ميجرات_برومبت_ميجراتيونس` | `yoyo.scripts.migrate.prompt_migrations` | دالة |
| `يويو_سكريبتس_ميجرات_بريك_قفل` | `yoyo.scripts.migrate.break_lock` | دالة |
| `يويو_سكريبتس_ميجرات_جلب_ميجراتيونس` | `yoyo.scripts.migrate.get_migrations` | دالة |
| `يويو_سكريبتس_ميجرات_ديفيلوب` | `yoyo.scripts.migrate.develop` | دالة |
| `يويو_سكريبتس_ميجرات_رولباك` | `yoyo.scripts.migrate.rollback` | دالة |
| `يويو_سكريبتس_ميجرات_ريبلي` | `yoyo.scripts.migrate.reapply` | دالة |
| `يويو_سكريبتس_ميجرات_صفّي_ميجراتيونس` | `yoyo.scripts.migrate.filter_migrations` | دالة |
| `يويو_سكريبتس_ميجرات_قائمة_ميجراتيونس` | `yoyo.scripts.migrate.list_migrations` | دالة |
| `يويو_سكريبتس_ميجرات_مارك` | `yoyo.scripts.migrate.mark` | دالة |
| `يويو_سكريبتس_ميجرات_ميجراتيونس_إلى_ريفيسيون` | `yoyo.scripts.migrate.migrations_to_revision` | دالة |
| `يويو_سكريبتس_ميجرات_ونمارك` | `yoyo.scripts.migrate.unmark` | دالة |
| `يويو_سكريبتس_ميجرات_ينستال_ارجبارسيرس` | `yoyo.scripts.migrate.install_argparsers` | دالة |
| `يويو_سكريبتس_مين_بارس_ارجس` | `yoyo.scripts.main.parse_args` | دالة |
| `يويو_سكريبتس_مين_برومبت_ساف_إعداد` | `yoyo.scripts.main.prompt_save_config` | دالة |
| `يويو_سكريبتس_مين_جلب_باكيند` | `yoyo.scripts.main.get_backend` | دالة |
| `يويو_سكريبتس_مين_كونفيجور_تسجيل` | `yoyo.scripts.main.configure_logging` | دالة |
| `يويو_سكريبتس_مين_ماك_ارجبارسير` | `yoyo.scripts.main.make_argparser` | دالة |
| `يويو_سكريبتس_مين_مين` | `yoyo.scripts.main.main` | دالة |
| `يويو_سكريبتس_مين_وبجراد_ليجاسي_إعداد` | `yoyo.scripts.main.upgrade_legacy_config` | دالة |
| `يويو_سكريبتس_مين_ينفاليد_ارجومينت` | `yoyo.scripts.main.InvalidArgument` | دالة |
| `يويو_سكريبتس_نيوميجراتيون_إنشاء_ويث_يديتور` | `yoyo.scripts.newmigration.create_with_editor` | دالة |
| `يويو_سكريبتس_نيوميجراتيون_جديد_ميجراتيون` | `yoyo.scripts.newmigration.new_migration` | دالة |
| `يويو_سكريبتس_نيوميجراتيون_سلوجيفي` | `yoyo.scripts.newmigration.slugify` | دالة |
| `يويو_سكريبتس_نيوميجراتيون_ماك_فيلينام` | `yoyo.scripts.newmigration.make_filename` | دالة |
| `يويو_سكريبتس_نيوميجراتيون_ينستال_ارجبارسيرس` | `yoyo.scripts.newmigration.install_argparsers` | دالة |
| `يويو_سكريبتس_ينيت_ينستال_ارجبارسيرس` | `yoyo.scripts.init.install_argparsers` | دالة |
| `يويو_سكريبتس_ينيت_ينيت` | `yoyo.scripts.init.init` | دالة |
| `يويو_كونيكتيونس_باد_كونيكتيون_URI` | `yoyo.connections.BadConnectionURI` | دالة |
| `يويو_كونيكتيونس_بارس_وري` | `yoyo.connections.parse_uri` | دالة |
| `يويو_كونيكتيونس_جلب_باكيند` | `yoyo.connections.get_backend` | دالة |
| `يويو_كونيكتيونس_داتاباس_URI` | `yoyo.connections.DatabaseURI` | دالة |
| `يويو_ميجراتيونس_اقرأ_سقل_ميجراتيون` | `yoyo.migrations.read_sql_migration` | دالة |
| `يويو_ميجراتيونس_اقرأ_ميجراتيونس` | `yoyo.migrations.read_migrations` | دالة |
| `يويو_ميجراتيونس_انسيستورس` | `yoyo.migrations.ancestors` | دالة |
| `يويو_ميجراتيونس_بارس_ميتاداتا_فروم_سقل_كومينتس` | `yoyo.migrations.parse_metadata_from_sql_comments` | دالة |
| `يويو_ميجراتيونس_بوست_ابلي_هوك_ميجراتيون` | `yoyo.migrations.PostApplyHookMigration` | دالة |
| `يويو_ميجراتيونس_ترانساكتيون_غلاف` | `yoyo.migrations.TransactionWrapper` | دالة |
| `يويو_ميجراتيونس_ترانساكتيون_غلاف_ابلي` | `yoyo.migrations.TransactionWrapper.apply` | دالة |
| `يويو_ميجراتيونس_ترانساكتيون_غلاف_رولباك` | `yoyo.migrations.TransactionWrapper.rollback` | دالة |
| `يويو_ميجراتيونس_ترانساكتيونليس` | `yoyo.migrations.Transactionless` | دالة |
| `يويو_ميجراتيونس_ترانساكتيونليس_ابلي` | `yoyo.migrations.Transactionless.apply` | دالة |
| `يويو_ميجراتيونس_ترانساكتيونليس_رولباك` | `yoyo.migrations.Transactionless.rollback` | دالة |
| `يويو_ميجراتيونس_توبولوجيكال_رتّب` | `yoyo.migrations.topological_sort` | دالة |
| `يويو_ميجراتيونس_جلب_ميجراتيون_هاش` | `yoyo.migrations.get_migration_hash` | دالة |
| `يويو_ميجراتيونس_جمّع` | `yoyo.migrations.group` | دالة |
| `يويو_ميجراتيونس_ديسيندانتس` | `yoyo.migrations.descendants` | دالة |
| `يويو_ميجراتيونس_ستيب` | `yoyo.migrations.step` | دالة |
| `يويو_ميجراتيونس_ستيب_أساس` | `yoyo.migrations.StepBase` | دالة |
| `يويو_ميجراتيونس_ستيب_أساس_ابلي` | `yoyo.migrations.StepBase.apply` | دالة |
| `يويو_ميجراتيونس_ستيب_أساس_رولباك` | `yoyo.migrations.StepBase.rollback` | دالة |
| `يويو_ميجراتيونس_ستيب_جمّع` | `yoyo.migrations.StepGroup` | دالة |
| `يويو_ميجراتيونس_ستيب_جمّع_ابلي` | `yoyo.migrations.StepGroup.apply` | دالة |
| `يويو_ميجراتيونس_ستيب_جمّع_رولباك` | `yoyo.migrations.StepGroup.rollback` | دالة |
| `يويو_ميجراتيونس_ستيب_كوليكتور` | `yoyo.migrations.StepCollector` | دالة |
| `يويو_ميجراتيونس_ستيب_كوليكتور_أضف_ستيب` | `yoyo.migrations.StepCollector.add_step` | دالة |
| `يويو_ميجراتيونس_ستيب_كوليكتور_أضف_ستيب_جمّع` | `yoyo.migrations.StepCollector.add_step_group` | دالة |
| `يويو_ميجراتيونس_ستيب_كوليكتور_إنشاء_ستيبس` | `yoyo.migrations.StepCollector.create_steps` | دالة |
| `يويو_ميجراتيونس_ميجراتيون` | `yoyo.migrations.Migration` | دالة |
| `يويو_ميجراتيونس_ميجراتيون_بروسيس_ستيبس` | `yoyo.migrations.Migration.process_steps` | دالة |
| `يويو_ميجراتيونس_ميجراتيون_حمّل` | `yoyo.migrations.Migration.load` | دالة |
| `يويو_ميجراتيونس_ميجراتيون_ستيب` | `yoyo.migrations.MigrationStep` | دالة |
| `يويو_ميجراتيونس_ميجراتيون_ستيب_ابلي` | `yoyo.migrations.MigrationStep.apply` | دالة |
| `يويو_ميجراتيونس_ميجراتيون_ستيب_رولباك` | `yoyo.migrations.MigrationStep.rollback` | دالة |
| `يويو_ميجراتيونس_ميجراتيون_قائمة` | `yoyo.migrations.MigrationList` | دالة |
| `يويو_ميجراتيونس_ميجراتيون_قائمة_أدرج` | `yoyo.migrations.MigrationList.insert` | دالة |
| `يويو_ميجراتيونس_ميجراتيون_قائمة_تشيك_كونفليكتس` | `yoyo.migrations.MigrationList.check_conflicts` | دالة |
| `يويو_ميجراتيونس_ميجراتيون_قائمة_ريبلاك` | `yoyo.migrations.MigrationList.replace` | دالة |
| `يويو_ميجراتيونس_ميجراتيون_قائمة_صفّي` | `yoyo.migrations.MigrationList.filter` | دالة |
| `يويو_ميجراتيونس_ميجراتيون_هل_راو_سقل` | `yoyo.migrations.Migration.is_raw_sql` | دالة |
| `يويو_ميجراتيونس_هيدس` | `yoyo.migrations.heads` | دالة |
| `يويو_وتيلس_برومبت` | `yoyo.utils.prompt` | دالة |
| `يويو_وتيلس_بلورال` | `yoyo.utils.plural` | دالة |
| `يويو_وتيلس_تشانج_بارام_ستيل` | `yoyo.utils.change_param_style` | دالة |
| `يويو_وتيلس_جلب_عشوائي_نص` | `yoyo.utils.get_random_string` | دالة |
| `يويو_وتيلس_جلب_يديتور` | `yoyo.utils.get_editor` | دالة |
| `يويو_وتيلس_جيتش` | `yoyo.utils.getch` | دالة |
| `يويو_وتيلس_كونفيرم` | `yoyo.utils.confirm` | دالة |
| `يويو_وتيلس_ونيديكود` | `yoyo.utils.unidecode` | دالة |
| `يويو_يكسيبتيونس_باد_ميجراتيون` | `yoyo.exceptions.BadMigration` | دالة |
| `يويو_يكسيبتيونس_ريجيستير` | `yoyo.exceptions.register` | دالة |
| `يويو_يكسيبتيونس_قفل_مهلة` | `yoyo.exceptions.LockTimeout` | دالة |
| `يويو_يكسيبتيونس_ميجراتيون_كونفليكت` | `yoyo.exceptions.MigrationConflict` | دالة |
| `يويو_ينتيرنالميجراتيونس_جلب_كورينت_فيرسيون` | `yoyo.internalmigrations.get_current_version` | دالة |
| `يويو_ينتيرنالميجراتيونس_ف_1_إنشاء_ميجراتيون_تابل` | `yoyo.internalmigrations.v1.create_migration_table` | دالة |
| `يويو_ينتيرنالميجراتيونس_ف_1_وبجراد` | `yoyo.internalmigrations.v1.upgrade` | دالة |
| `يويو_ينتيرنالميجراتيونس_ف_2_إنشاء_سجل_تابل` | `yoyo.internalmigrations.v2.create_log_table` | دالة |
| `يويو_ينتيرنالميجراتيونس_ف_2_إنشاء_فيرسيون_تابل` | `yoyo.internalmigrations.v2.create_version_table` | دالة |
| `يويو_ينتيرنالميجراتيونس_ف_2_إنشاء_ميجراتيون_تابل` | `yoyo.internalmigrations.v2.create_migration_table` | دالة |
| `يويو_ينتيرنالميجراتيونس_ف_2_وبجراد` | `yoyo.internalmigrations.v2.upgrade` | دالة |
| `يويو_ينتيرنالميجراتيونس_مارك_ستشيما_فيرسيون` | `yoyo.internalmigrations.mark_schema_version` | دالة |
| `يويو_ينتيرنالميجراتيونس_نيدس_وبجرادينج` | `yoyo.internalmigrations.needs_upgrading` | دالة |
| `يويو_ينتيرنالميجراتيونس_وبجراد` | `yoyo.internalmigrations.upgrade` | دالة |
| `يويو_إعداد_إعداد_NEW_ميجراتيون_كوماند_KEY` | `yoyo.config.CONFIG_NEW_MIGRATION_COMMAND_KEY` | ثابت |
| `يويو_إعداد_إعداد_فيلينام` | `yoyo.config.CONFIG_FILENAME` | ثابت |
| `يويو_إعداد_إعداد_يديتور_KEY` | `yoyo.config.CONFIG_EDITOR_KEY` | ثابت |
| `يويو_إعداد_تضمين` | `yoyo.config.INCLUDE` | ثابت |
| `يويو_إعداد_ينهيريت` | `yoyo.config.INHERIT` | ثابت |
| `يويو_سكريبتس_مين_إعداد_فيلينام` | `yoyo.scripts.main.CONFIG_FILENAME` | ثابت |
| `يويو_سكريبتس_مين_ليجاسي_إعداد_فيلينام` | `yoyo.scripts.main.LEGACY_CONFIG_FILENAME` | ثابت |
| `يويو_سكريبتس_نيوميجراتيون_إعداد_NEW_ميجراتيون_كوماند_KEY` | `yoyo.scripts.newmigration.CONFIG_NEW_MIGRATION_COMMAND_KEY` | ثابت |
| `يويو_سكريبتس_ينيت_إعداد_فيلينام` | `yoyo.scripts.init.CONFIG_FILENAME` | ثابت |
| `يويو_وتيلس_إعداد_يديتور_KEY` | `yoyo.utils.CONFIG_EDITOR_KEY` | ثابت |
| `يويو_ينتيرنالميجراتيونس_USE_فيرسيون_TABLE_FROM` | `yoyo.internalmigrations.USE_VERSION_TABLE_FROM` | ثابت |
