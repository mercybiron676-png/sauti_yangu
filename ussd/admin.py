from django.contrib import admin
from.models import Resource, Report, Donation

# Register your models here.

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'county', 'town', 'phone', 'is_active')
    list_filter = ('type', 'county', 'is_active')
    search_fields = ('name', 'town')


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('case_id', 'incident_type', 'county', 'status', 'created_at')
    list_filter = ('status', 'incident_type', 'county')
    
@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ('checkout_request_id', 'amount', 'status', 'receipt', 'created_at')
    list_filter = ('status',)
    readonly_fields = ('checkout_request_id', 'amount', 'status', 'receipt', 'created_at')   