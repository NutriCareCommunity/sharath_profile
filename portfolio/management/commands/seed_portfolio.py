from django.core.management.base import BaseCommand
from portfolio.models import Profile, Skill, Project, Education, Certification

class Command(BaseCommand):
    help = "Create the initial portfolio content. Safe to run more than once."

    def handle(self, *args, **options):
        Profile.objects.get_or_create(
            pk=1,
            defaults={
                "name": "Vishnu Vardhini",
                "headline": "Aspiring AI&ML Engineer | B.tech CSE(AI&ML)Student,CBIT|Python Developer|Open to Internships",
                "intro": "I am a B.Tech Computer Science student specializing in Artificial Intelligence and Machine Learning at CBIT. I enjoy turning concepts into practical projects and continuously improving my Python and machine-learning skills.",
                "about": "My learning journey combines computer science fundamentals with hands-on work in Python, machine learning, and hardware-connected prototypes. I am currently pursuing an AI & Data Science program and looking for opportunities to contribute, learn from experienced teams, and grow as an engineer.",
                "email": "vishnuvardhinivasantha@gmail.com",
                "location": "Hyderabad, India",
                "linkedin_url": "https://www.linkedin.com/in/vishnu-vardhini-vasantha-230606370",
                "github_url": "https://github.com/VISHNU10-V",
                "availability": "Open to internships",
            },
        )
        skills = [
            ("Python", "Programming"), ("Machine Learning", "AI & ML"),
            ("Artificial Intelligence", "AI & ML"), ("Data Analysis", "Data"),
            ("Pandas", "Data"), ("NumPy", "Data"), ("Scikit-learn", "AI & ML"),
            ("HTML", "Web"), ("CSS", "Web"), ("JavaScript", "Web"),
            ("Django", "Web"), ("SQLite", "Database"), ("Git & GitHub", "Tools"),
            ("Arduino", "Hardware"),
        ]
        for i, (name, category) in enumerate(skills):
            Skill.objects.get_or_create(name=name, defaults={"category": category, "sort_order": i})

        projects = [
            {
                "title": "Pet Emotion Recognition using MobileNetV2",
                "summary": "An image-classification project exploring deep learning to recognize emotional expressions in pet images.",
                "details": "Built as a practical computer-vision learning project using the MobileNetV2 architecture. Add your dataset, model metrics, notebook link, and a demo URL in the admin when ready.",
                "technologies": "Python, Deep Learning, TensorFlow/Keras, MobileNetV2, Computer Vision",
                "sort_order": 1,
            },
            {
                "title": "Smart Cash Access",
                "summary": "An Arduino and servo-based hardware prototype exploring controlled access through a remote-authorization concept.",
                "details": "The current version is an initial hardware prototype. The project explores how a simple physical mechanism can be connected to an authorization workflow. Add the final circuit, code repository, and demo when published.",
                "technologies": "Arduino, Servo Motor, Embedded Systems, Prototyping",
                "sort_order": 2,
            },
            {
                "title": "Flight Price Prediction",
                "summary": "A supervised machine-learning project comparing regression models to estimate domestic flight ticket prices.",
                "details": "Prepared and cleaned a 300,153-row dataset, handled categorical and numerical features through a preprocessing pipeline, and compared Linear Regression, Decision Tree, and Random Forest. Recorded test R² scores: 0.9154, 0.9532, and 0.9628 respectively. Verify metrics and add your notebook link before public release.",
                "technologies": "Python, Pandas, Scikit-learn, Regression, Random Forest, Data Preprocessing",
                "sort_order": 3,
            },
        ]
        for p in projects:
            Project.objects.get_or_create(title=p["title"], defaults=p)

        education = [
            {
                "qualification": "B.Tech — Computer Science and Engineering (AI & ML)",
                "institution": "Chaitanya Bharathi Institute of Technology (CBIT)",
                "period": "2024–2028",
                "description": "Undergraduate student.",
                "sort_order": 1,
            },
        ]
        for e in education:
            Education.objects.get_or_create(qualification=e["qualification"], defaults=e)

        certs = [
            {
                "name": "AI & Data Science Program",
                "issuer": "Vishlesan i-Hub Foundation, IIT Patna × Techademy",
                "period": "2026–2027",
                "status": "Currently pursuing",
                "sort_order": 1,
            },
            {
                "name": "Python Programming Internship",
                "issuer": "InspireLeap",
                "period": "",
                "status": "Completed",
                "sort_order": 2,
            },
        ]
        for c in certs:
            Certification.objects.get_or_create(name=c["name"], defaults=c)

        self.stdout.write(self.style.SUCCESS("Portfolio starter content is ready. Review it in /admin/."))
