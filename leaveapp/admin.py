from django.contrib import admin
from . models import Leave

@admin.register(Leave)
class LeaveAdmin(admin.ModelAdmin):
    list_display = ('employee_name', 'employee_id', 'leave_type', 'from_date', 'to_date', 'status')
    list_filter = ('leave_type', 'status')
    search_fields = ('employee_name', 'employee_id')

