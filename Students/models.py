from django.db import models

#1- Modele Departement
class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    #Relation OneToOne avec Teacher (Chef de departement)
    head = models.OneToOneField(
        'Teacher', #la classe Teacher sera definie plus bas 
        on_delete=models.SET_NULL, 
        null=True,
        blank=True,
        related_name='headed_department'
    )
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
        verbose_name = "Department"
        verbose_name_plural = "Departments"

#2- Modele Professeur (depend du departement)
class Teacher(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    hire_date = models.DateField() #date d'embauche
    is_active = models.BooleanField(default=True)

    #Relation ForeignKey : Un professeur appartient a un departement
    Department = models.ForeignKey(
        'Department',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='teachers'
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    class Meta:
        ordering = ['last_name', 'first_name']
        verbose_name = "Teacher"
        verbose_name_plural = "Teachers"

#3- Modele cours (depend du professeur)
class Course(models.Model):
    code = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=50)
    description = models.TextField()
    credits = models.IntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    Teacher = models.ForeignKey(
        'Teacher',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='courses'
    )

    def __str__(self):
        return f"{self.code} - {self.title}"
    
    class Meta:
        ordering = ['code']
        verbose_name = "Course"
        verbose_name_plural = "Courses"

#4- Modele Etudiant (independant)
class Student(models.Model):
    #champs du modele (Colonnes de la table)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True) #Email unique pour chaque etudiant
    date_of_birth = models.DateField()
    enrollment_date = models.DateField(auto_now_add=True) #date d'inscription automatique
    is_active = models.BooleanField(default=True) #Indique si l'etudiant est actif

    Courses = models.ManyToManyField(
        'Course',
        related_name='students',
        through= 'Enrollment' #relation intermediaire pour stocker des infos supplementaires
    )

    #methode pour afficher l'objet
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    #methode personalisée
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    #calcule la moyenne des notes de l'etudiant
    def get_average_grade(self): 
        enrollments = self.enrollments_set.filter(grade__isnull=False)
        if enrollments.exists():
            total = sum(enrollment.grade for enrollment in enrollments)
            return total / enrollments.count()
        return 0
    
    class Meta:
        ordering = ['last_name', 'first_name'] #Ordre par defaut pour les requetes
        verbose_name = "Student"
        verbose_name_plural = "Students"
    
#5- Modele d'inscription (relation intermediaire entre Student et Course)
class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrollment_date = models.DateField(auto_now_add=True)
    #note de l'etudiant dans le cours
    grade = models.DecimalField(
        max_digits=4,
        decimal_places=2, 
        null=True, 
        blank=True
    )
    status = models.CharField(
        max_length=20,
        choices=[
            ('enrolled', 'Inscrit'),
            ('completed', 'Terminé'),
            ('dropped', 'Abandonné')
        ],
        default='enrolled'
    )

    def __str__(self):
        return f"{self.student.get_full_name()} enrolled in {self.course.title}"
    
    class Meta:
        unique_together = ('student', 'course') #Un etudiant ne peut s'inscrire qu'une seule fois a un cours
        ordering = ['-enrollment_date']
        verbose_name = "Enrollment"
        verbose_name_plural = "Enrollments"

#6- Modele Profile de l'etudiant (extension du modele Student)
class StudentProfile(models.Model):
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name='profile'
    )
    address = models.CharField()
    city = models.CharField(max_length=100,)
    country = models.CharField(max_length=100, default='Cameroon')
    postal_code = models.CharField(max_length=20,)
    phone_number = models.CharField(max_length=15,)
    emergency_contact = models.CharField(max_length=100,)
    emergency_phone = models.CharField(max_length=15,)
    bio = models.TextField(blank=True, null=True)
    photo = models.ImageField(upload_to='student_photos/', blank=True, null=True)

    def __str__(self):
        return f"Profile de {self.student}"
    
    class Meta:
        verbose_name = "Student Profile"
        verbose_name_plural = "Student Profiles"