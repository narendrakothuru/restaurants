from django.contrib import admin

# Register your models here.

from manage_user.models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'role', 'phone', 'email', 'status', 'created_at')
    search_fields = ('name', 'phone', 'email')
    list_filter = ('role', 'status')

