from django.db import migrations


# The original openIMIS migration 0025 adds this JSON extension field to
# core_Mutation_Log. Some legacy bootstrap paths marked that migration applied
# without applying the DDL, so the Users page can fail when the model query
# selects JsonExt. Keep this repair additive and safe for already-correct DBs.
SQL = '''
ALTER TABLE "core_Mutation_Log"
ADD COLUMN IF NOT EXISTS "JsonExt" jsonb NULL;
'''


class Migration(migrations.Migration):
    dependencies = [("core", "0039_healthpay_legacy_schema_compat")]

    operations = [
        migrations.RunSQL(
            sql=SQL,
            reverse_sql=migrations.RunSQL.noop,
            state_operations=[],
        )
    ]
