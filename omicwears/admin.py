from django.contrib import admin
from .models import ContactForm

class ContactFormAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'address', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email', 'phone')
    prepopulated_fields = {'slug': ('name',)}
# Register your models here.
admin.site.register(ContactForm,ContactFormAdmin)