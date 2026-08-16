from django.db import models


class UniversityLogo(models.Model):
    university_name = models.CharField(max_length=200, unique=True)
    logo = models.ImageField(upload_to="university_logos/")
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["university_name"]

    def __str__(self):
        return self.university_name


class Submission(models.Model):
    university = models.ForeignKey(
        UniversityLogo,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="submissions",
    )

    # Used when the user chooses "Use My Own University".
    custom_university_name = models.CharField(
        max_length=200,
        blank=True,
        default="",
    )

    custom_logo = models.ImageField(
        upload_to="custom_logos/",
        null=True,
        blank=True,
    )

    submitted_by_name = models.CharField(max_length=150)
    roll = models.CharField(max_length=80)

    submitted_to_name = models.CharField(max_length=150)
    title = models.CharField(max_length=150)

    email = models.EmailField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.submitted_by_name} - {self.roll}"
