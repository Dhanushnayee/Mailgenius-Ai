"""Remove paid billing notification preference field from UserPreferences."""

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("accounts", "0011_resend_otp_tracking_and_purpose"),
    ]

    operations = [
        migrations.RemoveField(
            model_name="userpreferences",
            name="billing_notifications",
        ),
    ]
