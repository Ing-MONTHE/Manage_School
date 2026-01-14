from django.contrib import admin
from .models import Student, Course, Teacher, Department

# Enregistrement du modele Student dans l'admin Django
# admin.site.register(Student)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    #colonnes a afficher dans la liste des etudiants
    list_display = ('first_name', 'last_name', 'email', 'date_of_birth', 'enrollment_date', 'is_active')
    #colonnes pour filtrer les etudiants
    list_filter = ('is_active', 'enrollment_date')
    #champs pour la recherche
    search_fields = ('first_name', 'last_name', 'email')
    # ordre par defaut
    ordering = ('-enrollment_date',) #- pour ordre decroissant
    #champs en lecture seule
    readonly_fields = ('enrollment_date',)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'title', 'credits', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('code', 'title')
    ordering = ('code',)
    readonly_fields = ('created_at',)
    
@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'phone', 'hire_date', 'is_active', 'Department')
    list_filter = ('is_active', 'hire_date', 'Department')
    search_fields = ('first_name', 'last_name', 'email')
    ordering = ('-hire_date',)
    row_id_fields = ('Department',) #facilite la recherche du departement

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'head', 'teacher_count')
    list_filter = ('name',)
    search_fields = ('name', 'code')
    row_id_fields = ('head') #facilite la recherche du chef de departement

    def teacher_count(self, obj):
        #Affiche le nombre de professeurs dans le departement
        return obj.teachers.count()
    teacher_count.short_description = 'Number of Teachers'