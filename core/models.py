from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=150)
    tagline = models.CharField(max_length=250, blank=True)
    about = models.TextField(blank=True)
    photo = models.ImageField(upload_to="profile/", blank=True)
    resume = models.FileField(upload_to="resume/", blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=100, blank=True)
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    facebook = models.URLField(blank=True)
    reddit = models.URLField(blank=True)

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=120)
    category = models.CharField(max_length=60, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to="projects/", blank=True)
    tags = models.CharField(max_length=200, blank=True)
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-id"]

    def tag_list(self):
        return [t.strip() for t in self.tags.split(",") if t.strip()]

    def __str__(self):
        return self.title


class Skill(models.Model):
    CATEGORIES = [("Security", "Security"), ("Tools", "Tools"),
                  ("Development", "Development"), ("Other", "Other")]
    name = models.CharField(max_length=60)
    category = models.CharField(max_length=20, choices=CATEGORIES, default="Security")

    class Meta:
        ordering = ["category", "name"]

    def __str__(self):
        return self.name


class Certification(models.Model):
    title = models.CharField(max_length=150)
    issuer = models.CharField(max_length=100, blank=True)
    year = models.CharField(max_length=10, blank=True)
    credential_url = models.URLField(blank=True)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return self.title


class Achievement(models.Model):
    title = models.CharField(max_length=150)
    description = models.CharField(max_length=300, blank=True)
    year = models.CharField(max_length=10, blank=True)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return self.title


class Education(models.Model):
    degree = models.CharField(max_length=150)
    institution = models.CharField(max_length=150)
    period = models.CharField(max_length=30, blank=True)

    def __str__(self):
        return self.degree