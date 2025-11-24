from django.db import models
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("detail-category", args=[str(self.id)])

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"


class Ad(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to="ads/")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    date_created = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="ads")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("detail-ad", args=[str(self.id)])

    class Meta:
        verbose_name = "Ad"
        verbose_name_plural = "Ads"
