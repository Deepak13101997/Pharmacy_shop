from django.contrib import admin
from .models import CustomUser, Category, Product, Cart
from django.contrib.auth.admin import UserAdmin


# Custom User Admin
class CustomUserAdmin(UserAdmin):
    model = CustomUser

    fieldsets = UserAdmin.fieldsets + (
        ('User Type', {'fields': ('user_type',)}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('User Type', {'fields': ('user_type',)}),
    )


# Category Admin
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'status', 'created_at')
    search_fields = ('name',)
    list_filter = ('status',)


# Product Admin
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'vendor', 'selling_price', 'quantity', 'status')
    search_fields = ('name', 'vendor')
    list_filter = ('status', 'trending', 'category')



# Register models
admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)
