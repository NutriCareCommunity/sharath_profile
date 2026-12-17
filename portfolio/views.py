from django.contrib import messages
from django.core.mail import send_mail
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_GET, require_POST
from django.utils.html import strip_tags
from .models import Profile, Skill, Project, Education, Certification, ContactMessage

def home(request):
    profile = Profile.objects.first()
    if profile is None:
        # Safe fallback until the initial-data command is run.
        profile = Profile(
            name="Vishnu Vardhini",
            headline="Aspiring AI&ML Engineer | B.tech CSE(AI&ML)Student,CBIT|Python Developer|Open to Internships",
            email="vishnuvardhinivasantha@gmail.com",
            location="Hyderabad, India",
        )
    context = {
        "profile": profile,
        "skills": Skill.objects.all(),
        "projects": Project.objects.filter(featured=True),
        "education": Education.objects.all(),
        "certifications": Certification.objects.all(),
    }
    return render(request, "portfolio/home.html", context)

@require_POST
def contact(request):
    # Honeypot field: humans leave it empty; simple bots often fill it.
    if request.POST.get("website"):
        return redirect("home")
    last_sent = request.session.get("last_contact_submit")
    import time
    now = int(time.time())
    if last_sent and now - int(last_sent) < 30:
        messages.error(request, "Please wait a little before sending another message.")
        return redirect("/#contact")

    name = strip_tags(request.POST.get("name", "")).strip()[:100]
    email = request.POST.get("email", "").strip()[:254]
    subject = strip_tags(request.POST.get("subject", "")).strip()[:160]
    body = strip_tags(request.POST.get("message", "")).strip()[:4000]

    from django.core.validators import validate_email
    from django.core.exceptions import ValidationError
    if not name or not subject or len(body) < 10:
        messages.error(request, "Please complete every field. Your message must be at least 10 characters.")
        return redirect("/#contact")
    try:
        validate_email(email)
    except ValidationError:
        messages.error(request, "Please enter a valid email address.")
        return redirect("/#contact")

    ContactMessage.objects.create(name=name, email=email, subject=subject, message=body)
    profile = Profile.objects.first()
    recipient = getattr(profile, "email", "vishnuvardhinivasantha@gmail.com")
    try:
        from django.conf import settings
        send_mail(
            subject=f"Portfolio enquiry: {subject}",
            message=f"From: {name} <{email}>\\n\\n{body}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.CONTACT_NOTIFICATION_EMAIL or recipient],
            fail_silently=True,
        )
    except Exception:
        # Message is safely stored in the admin even if email is not configured.
        pass
    request.session["last_contact_submit"] = now
    messages.success(request, "Thank you — your message has been received.")
    return redirect("/#contact")

@require_GET
def health(request):
    return JsonResponse({"status": "ok"})
