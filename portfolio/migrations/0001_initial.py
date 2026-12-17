# Generated for the portfolio's initial schema.
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Profile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(default="Vishnu Vardhini", max_length=120)),
                ("headline", models.CharField(default="Aspiring AI&ML Engineer | B.tech CSE(AI&ML)Student,CBIT|Python Developer|Open to Internships", max_length=240)),
                ("intro", models.TextField(default="I am an undergraduate Computer Science student specializing in Artificial Intelligence and Machine Learning, building practical projects and strengthening my problem-solving skills.")),
                ("about", models.TextField(default="I enjoy learning by building. My interests include Python development, machine learning, and applying technology to practical problems.")),
                ("email", models.EmailField(default="vishnuvardhinivasantha@gmail.com", max_length=254)),
                ("location", models.CharField(default="Hyderabad, India", max_length=120)),
                ("linkedin_url", models.URLField(default="https://www.linkedin.com/in/vishnu-vardhini-vasantha-230606370", max_length=200)),
                ("github_url", models.URLField(default="https://github.com/VISHNU10-V", max_length=200)),
                ("resume_url", models.URLField(blank=True, max_length=200, help_text="Optional public URL to your latest PDF resume.")),
                ("availability", models.CharField(default="Open to internships", max_length=120)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"verbose_name": "Profile", "verbose_name_plural": "Profile"},
        ),
        migrations.CreateModel(
            name="Skill",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=80, unique=True)),
                ("category", models.CharField(default="Technical", max_length=80)),
                ("sort_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["sort_order", "name"]},
        ),
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=160)),
                ("slug", models.SlugField(blank=True, max_length=180, unique=True)),
                ("summary", models.TextField()),
                ("details", models.TextField(blank=True)),
                ("technologies", models.CharField(blank=True, help_text="Comma-separated technologies.", max_length=240)),
                ("github_url", models.URLField(blank=True, max_length=200)),
                ("live_url", models.URLField(blank=True, max_length=200)),
                ("featured", models.BooleanField(default=True)),
                ("sort_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["sort_order", "-id"]},
        ),
        migrations.CreateModel(
            name="Education",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("qualification", models.CharField(max_length=160)),
                ("institution", models.CharField(max_length=180)),
                ("period", models.CharField(blank=True, max_length=80)),
                ("description", models.TextField(blank=True)),
                ("sort_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["sort_order", "-id"]},
        ),
        migrations.CreateModel(
            name="Certification",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=180)),
                ("issuer", models.CharField(max_length=180)),
                ("period", models.CharField(blank=True, max_length=80)),
                ("status", models.CharField(blank=True, help_text="For example: Completed or Currently pursuing.", max_length=80)),
                ("credential_url", models.URLField(blank=True, max_length=200)),
                ("sort_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["sort_order", "-id"]},
        ),
        migrations.CreateModel(
            name="ContactMessage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100)),
                ("email", models.EmailField(max_length=254)),
                ("subject", models.CharField(max_length=160)),
                ("message", models.TextField(max_length=4000)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("is_read", models.BooleanField(default=False)),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]
