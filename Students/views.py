from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Student, Course, Teacher, Department, Enrollment
from .forms import StudentForm, EnrollmentForm, CourseForm
from django.contrib.auth.decorators import login_required


def home(request):
    context = {
        'total_students': Student.objects.count(),
        'total_courses': Course.objects.count(),
        'total_teachers': Teacher.objects.count(),
        'total_departments': Department.objects.count(),
    }
    return render(request, 'Students/home.html', context)

def student_list(request):
    students = Student.objects.all().order_by('last_name', 'first_name')
    context = {
        'students': students,
        'total': students.count()
    }
    return render(request, 'Students/student_list.html', context)

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    enrollments = Enrollment.objects.filter(student=student).select_related('course')
    context = {
        'student': student,
        'enrollments': enrollments,
        'average': student.get_average_grade()
    }
    return render(request, 'Students/student_detail.html', context)

def course_list(request):
    courses = Course.objects.all().select_related('Teacher').order_by('code')
    context = {
        'courses': courses,
        'total': courses.count()
    }
    return render(request, 'Students/course_list.html', context)

# CREATE - Créer un étudiant
@login_required
def student_create(request):
    """
    Vue pour créer un nouvel étudiant
    """
    if request.method == 'POST':
        # Si le formulaire est soumis
        form = StudentForm(request.POST)
        if form.is_valid():
            # Si les données sont valides
            student = form.save()  # Sauvegarder en base de données
            messages.success(request, f'Étudiant {student.get_full_name()} créé avec succès !')
            return redirect('student_detail', pk=student.pk)
        else:
            # Si erreurs, elles seront affichées dans le template
            messages.error(request, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        # Si on arrive sur la page (GET)
        form = StudentForm()
    
    context = {'form': form, 'action': 'Créer'}
    return render(request, 'Students/student_form.html', context)


# UPDATE - Modifier un étudiant
@login_required
def student_update(request, student_id):
    """
    Vue pour modifier un étudiant existant
    """
    student = get_object_or_404(Student, pk=student_id)
    
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)  # instance = l'objet à modifier
        if form.is_valid():
            student = form.save()
            messages.success(request, f'Étudiant {student.get_full_name()} modifié avec succès !')
            return redirect('student_detail', pk=student.pk)
        else:
            messages.error(request, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        form = StudentForm(instance=student)  # Pré-remplir avec les données existantes
    
    context = {
        'form': form,
        'action': 'Modifier',
        'student': student
    }
    return render(request, 'Students/student_form.html', context)


# DELETE - Supprimer un étudiant
@login_required
def student_delete(request, student_id):
    """
    Vue pour supprimer un étudiant
    """
    student = get_object_or_404(Student, pk=student_id)
    
    if request.method == 'POST':
        # Confirmation de suppression
        student_name = student.get_full_name()
        student.delete()
        messages.success(request, f'Étudiant {student_name} supprimé avec succès.')
        return redirect('student_list')
    
    context = {'student': student}
    return render(request, 'Students/student_confirm_delete.html', context)


# CREATE - Inscrire un étudiant à un cours
def enrollment_create(request):
    """
    Vue pour créer une inscription
    """
    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            enrollment = form.save()
            messages.success(request, f'{enrollment.student} inscrit à {enrollment.course} avec succès !')
            return redirect('student_detail', pk=enrollment.student.pk)
        else:
            messages.error(request, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        form = EnrollmentForm()
    
    context = {'form': form}
    return render(request, 'Students/enrollment_form.html', context)


# CREATE/UPDATE - Cours
def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save()
            messages.success(request, f'Cours {course.code} créé avec succès !')
            return redirect('course_list')
    else:
        form = CourseForm()
    
    context = {'form': form, 'action': 'Créer'}
    return render(request, 'Students/course_form.html', context)

def course_update(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            course = form.save()
            messages.success(request, f'Cours {course.code} modifié avec succès !')
            return redirect('course_list')
    else:
        form = CourseForm(instance=course)
    
    context = {'form': form, 'action': 'Modifier', 'course': course}
    return render(request, 'Students/course_form.html', context)

def course_delete(request, course_id):
    """
    Vue pour supprimer un cours
    """
    course = get_object_or_404(Course, pk=course_id)
    
    if request.method == 'POST':
        course_code = course.code
        course.delete()
        messages.success(request, f'Cours {course_code} supprimé avec succès.')
        return redirect('course_list')
    
    context = {'course': course}
    return render(request, 'Students/course_confirm_delete.html', context)
