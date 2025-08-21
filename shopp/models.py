from django.db import models

class Timestamp(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Category(Timestamp):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]  

    def __str__(self):
        return self.name


class Product(Timestamp):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products"
    )
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2) 
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="products/", blank=True)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"{self.name} - {self.price} - {self.description[:20]} - {self.active}"

SIZE_CHOICES = [
    ("XS", "XS"), ("S", "S"), ("M", "M"),
    ("L", "L"), ("XL", "XL"), ("XXL", "XXL"),
]


class Variant(Timestamp):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="variants")
    size = models.CharField(max_length=4, choices=SIZE_CHOICES)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"{self.product.name} - {self.size}"

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="products/gallery/")

    def __str__(self):
        return f"Image for {self.product.name}"
