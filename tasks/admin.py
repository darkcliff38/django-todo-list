from django.contrib import admin
from .models import Task

class TaskAdmin(admin.ModelAdmin):
    # Campos que se muestran en la lista del panel (en lugar de solo el título)
    list_display = ('title', 'completed', 'created_date') 
    
    # Añade un filtro lateral para filtrar por estado
    list_filter = ('completed', 'created_date')
    
    # Añade un campo de búsqueda en la parte superior
    search_fields = ('title',)

admin.site.register(Task, TaskAdmin)