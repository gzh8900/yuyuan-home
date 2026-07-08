from django.contrib import admin
from .models import Contract
from django.utils.html import format_html

@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    # 列表显示字段
    list_display = ('contact', 'phone', 'company', 'project_type', 'quantity', 'city', 'budget', 'created_at', 'remark_short')
    list_filter = ('project_type', 'city', 'budget', 'created_at')
    search_fields = ('contact', 'phone', 'company', 'city', 'remark')
    readonly_fields = ('created_at',)
    list_per_page = 20
    date_hierarchy = 'created_at'

    # 详情页字段分组
    fieldsets = (
        ('基本信息', {
            'fields': ('contact', 'phone', 'company')
        }),
        ('项目信息', {
            'fields': ('project_type', 'quantity', 'city', 'budget')
        }),
        ('需求详情', {
            'fields': ('remark', 'created_at')
        }),
    )

    def remark_short(self, obj):
        if obj.remark:
            return obj.remark[:30] + ('...' if len(obj.remark) > 30 else '')
        return '-'
    remark_short.short_description = '需求摘要'
