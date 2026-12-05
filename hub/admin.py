from django.contrib import admin
from .models import (
    AgriUpdate,
    ContactMessage,
    Crop,
    FarmerRegistration,
    FarmingTip,
    FieldPlot,
    UserProfile,
)


@admin.register(Crop)
class CropAdmin(admin.ModelAdmin):
    list_display = ('name', 'crop_type', 'season', 'soil_type', 'expected_yield', 'is_featured', 'updated_at')
    list_filter = ('crop_type', 'season', 'soil_type', 'is_featured')
    search_fields = ('name', 'description', 'soil_type', 'expected_yield')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('is_featured',)
    ordering = ('-updated_at',)


@admin.register(FarmingTip)
class FarmingTipAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'priority', 'impact_metric', 'is_active', 'created_at')
    list_filter = ('category', 'priority', 'is_active')
    search_fields = ('title', 'summary', 'impact_metric')
    list_editable = ('is_active', 'priority')


@admin.register(AgriUpdate)
class AgriUpdateAdmin(admin.ModelAdmin):
    list_display = ('title', 'tag', 'source', 'published_date', 'is_urgent')
    list_filter = ('tag', 'is_urgent', 'published_date')
    search_fields = ('title', 'summary', 'source')
    list_editable = ('is_urgent',)


@admin.register(FarmerRegistration)
class FarmerRegistrationAdmin(admin.ModelAdmin):
    list_display = ('farmer_name', 'email', 'phone', 'location', 'crop_type', 'land_area', 'registered_at')
    list_filter = ('crop_type', 'registered_at')
    search_fields = ('farmer_name', 'email', 'location', 'phone')
    readonly_fields = ('registered_at',)


@admin.register(FieldPlot)
class FieldPlotAdmin(admin.ModelAdmin):
    list_display = ('plot_name', 'location', 'area_hectares', 'crop', 'irrigation_method', 'soil_moisture_pct', 'status', 'owner')
    list_filter = ('status', 'irrigation_method')
    search_fields = ('plot_name', 'location', 'crop__name')


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'location', 'specialty', 'has_avatar', 'updated_at')
    search_fields = ('user__username', 'user__email', 'location', 'specialty')
    readonly_fields = ('updated_at',)

    @admin.display(boolean=True, description='Custom Avatar')
    def has_avatar(self, obj):
        return bool(obj.avatar)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('subject', 'name', 'email', 'created_at')
    search_fields = ('subject', 'name', 'email', 'message')
    readonly_fields = ('created_at',)
