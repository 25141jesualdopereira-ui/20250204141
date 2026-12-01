from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    technology = models.CharField(max_length=50)
    image = models.ImageField(upload_to="portfolio/images/", blank=True, null=True)
    project_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Profile(models.Model):
    full_name = models.CharField(max_length=150)
    photo = models.ImageField(upload_to="profile/", blank=True)
    profession = models.CharField(max_length=150)
    introduction = models.TextField()
    biography = models.TextField()
    birth_date = models.DateField(blank=True, null=True)
    birthplace = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30)

    def __str__(self):
        return self.full_name       

class Education(models.Model):
    institution = models.CharField(max_length=200)
    level = models.CharField(max_length=100)
    start_year = models.PositiveSmallIntegerField()
    end_year = models.PositiveSmallIntegerField(blank=True, null=True)

    class Meta:
        ordering = ["-start_year", "-id"]

    def __str__(self):
        return f"{self.institution} — {self.level}"

class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name  

class Experience(models.Model):
    organization = models.CharField(max_length=200)
    position = models.CharField(max_length=150)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    description = models.TextField()

    class Meta:
        ordering = ["-start_date", "-id"]

    def __str__(self):
        return f"{self.position} — {self.organization}"