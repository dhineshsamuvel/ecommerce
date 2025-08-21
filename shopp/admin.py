from django.contrib import admin
from .models import Category, Product, Variant, ProductImage


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1   # how many empty image fields to show


class VariantInline(admin.TabularInline):
    model = Variant
    extra = 1   # how many empty variant fields to show


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "created", "updated")
    prepopulated_fields = {"slug": ("name",)}  # auto-generate slug from name
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "active", "created")
    list_filter = ("active", "category")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}  # auto-generate slug from name
    inlines = [VariantInline, ProductImageInline]  # add variants & images inside product page


@admin.register(Variant)
class VariantAdmin(admin.ModelAdmin):
    list_display = ("product", "size", "created")
    list_filter = ("size", "product")
    search_fields = ("product__name",)


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ("product", "image")
