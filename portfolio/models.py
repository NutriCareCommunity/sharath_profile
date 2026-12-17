from django.db import models
from django.utils.text import slugify

class Profile(models.Model):
    name = models.CharField(max_length=120, default="Vishnu Vardhini")
    headline = models.CharField(max_length=240, default="Aspiring AI&ML Engineer | B.tech CSE(AI&ML)Student,CBIT|Python Developer|Open to Internships")
    intro = models.TextField(default="I am an undergraduate Computer Science student specializing in Artificial Intelligence and Machine Learning, building practical projects and strengthening my problem-solving skills.")
    about = models.TextField(default="I enjoy learning by building. My interests include Python development, machine learning, and applying technology to practical problems.")
    email = models.EmailField(default="vishnuvardhinivasantha@gmail.com")
    location = models.CharField(max_length=120, default="Hyderabad, India")
    linkedin_url = models.URLField(default="https://www.linkedin.com/in/vishnu-vardhini-vasantha-230606370")
    github_url = models.URLField(default="https://github.com/VISHNU10-V")
    resume_url = models.URLField(blank=True, help_text="Optional public URL to your latest PDF resume.")
    availability = models.CharField(max_length=120, default="Open to internships")
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

class Skill(models.Model):
    name = models.CharField(max_length=80, unique=True)
    category = models.CharField(max_length=80, default="Technical")
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    summary = models.TextField()
    details = models.TextField(blank=True)
    technologies = models.CharField(max_length=240, blank=True, help_text="Comma-separated technologies.")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    featured = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "-id"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class Education(models.Model):
    qualification = models.CharField(max_length=160)
    institution = models.CharField(max_length=180)
    period = models.CharField(max_length=80, blank=True)
    description = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "-id"]

    def __str__(self):
        return f"{self.qualification} — {self.institution}"

class Certification(models.Model):
    name = models.CharField(max_length=180)
    issuer = models.CharField(max_length=180)
    period = models.CharField(max_length=80, blank=True)
    status = models.CharField(max_length=80, blank=True, help_text="For example: Completed or Currently pursuing.")
    credential_url = models.URLField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "-id"]

    def __str__(self):
        return self.name

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=160)
    message = models.TextField(max_length=4000)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.subject} — {self.name}"
