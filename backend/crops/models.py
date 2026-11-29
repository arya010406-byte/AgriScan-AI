from django.db import models


class Crop(models.Model):
    name = models.CharField(max_length=100)
    scientific_name = models.CharField(max_length=150, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="crop_images/", blank=True, null=True)

    def __str__(self):
        return self.name

class Disease(models.Model):
    crop = models.ForeignKey(
        Crop,
        on_delete=models.CASCADE,
        related_name="diseases"
    )
    name = models.CharField(max_length=150)
    symptoms = models.TextField()
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.crop.name} - {self.name}"