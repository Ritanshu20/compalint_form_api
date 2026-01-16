"""
Django Admin Configuration - Admin panel mein complaints ko manage karne ke liye.
"""
from django.contrib import admin
from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    """
    Admin panel configuration for Complaint model.
    """
    # List display - list view mein kya fields dikhenge
    list_display = [
        'case_no',
        'case_date',
        'property_name',
        'invoice_no',
        'category',
        'sub_category',
        'priority',
        'status',
        'type',
        'created_at',
    ]
    
    # List filter - sidebar mein filters
    list_filter = [
        'status',
        'priority',
        'category',
        'sub_category',
        'type',
        'case_date',
        'created_at',
    ]
    
    # Search fields - search bar mein kya search kar sakte hain
    search_fields = [
        'case_no',
        'property_name',
        'invoice_no',
        'details',
        'branch',
        'shade',
        'line_item',
    ]
    
    # Read-only fields - edit nahi kar sakte
    readonly_fields = ['case_no', 'created_at', 'updated_at']
    
    # Fieldsets - form ko sections mein divide karta hai
    fieldsets = (
        ('Case Information', {
            'fields': ('case_no', 'case_date', 'property_name', 'invoice_no')
        }),
        ('Product Details', {
            'fields': ('shade', 'line_item', 'mfd')
        }),
        ('Organization', {
            'fields': ('branch',)
        }),
        ('Classification', {
            'fields': ('category', 'sub_category', 'type')
        }),
        ('Priority & Status', {
            'fields': ('priority', 'status')
        }),
        ('Details', {
            'fields': ('details',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    
    # Ordering
    ordering = ['-case_date', '-created_at']
