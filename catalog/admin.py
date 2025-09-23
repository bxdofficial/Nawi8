from django.contrib import admin
from .models import Category, Tag, Product, ProductImage, ProductVideo, Variant

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1

class VariantInline(admin.TabularInline):
    model = Variant
    extra = 1

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "sku", "price", "discount_percent", "discount_fixed", "is_new")
    search_fields = ("name", "sku")
    list_filter = ("category", "tags")
    inlines = [ProductImageInline, VariantInline]

admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(ProductVideo)
