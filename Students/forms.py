from django import forms
from .models import Student, Course, Teacher, Enrollment, Department

# Formulaire basé sur le modèle Student
class StudentForm(forms.ModelForm):
   #Formulaire pour créer/modifier un étudiant
    class Meta:
        model = Student  # Le modèle à utiliser
        fields = ['first_name', 'last_name', 'email', 'date_of_birth', 'is_active']
        # Ou pour TOUS les champs : fields = '__all__'
        # Ou pour exclure certains : exclude = ['enrollment_date']
        
        # Personnaliser les widgets (apparence des champs)
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Prénom'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de famille'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'email@exemple.com'
            }),
            'date_of_birth': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }
        
        # Personnaliser les labels
        labels = {
            'first_name': 'Prénom',
            'last_name': 'Nom',
            'email': 'Adresse Email',
            'date_of_birth': 'Date de Naissance',
            'is_active': 'Actif'
        }
        
        # Messages d'erreur personnalisés
        error_messages = {
            'email': {
                'unique': 'Un étudiant avec cet email existe déjà.',
                'invalid': 'Veuillez entrer une adresse email valide.'
            }
        }
    
    # Validation personnalisée
    def clean_email(self):
        """
        Vérifie que l'email est valide
        """
        email = self.cleaned_data.get('email')
        if email:
            # Vérifier le domaine
            if not email.endswith('@exemple.cm') and not email.endswith('@ecole.cm'):
                # On accepte quand même d'autres domaines, juste un avertissement
                pass
        return email
    
    def clean_date_of_birth(self):
        """
        Vérifie que l'étudiant a au moins 15 ans
        """
        from datetime import date, timedelta
        date_of_birth = self.cleaned_data.get('date_of_birth')
        if date_of_birth:
            age = (date.today() - date_of_birth).days / 365
            if age < 15:
                raise forms.ValidationError("L'étudiant doit avoir au moins 15 ans.")
            if age > 100:
                raise forms.ValidationError("Veuillez vérifier la date de naissance.")
        return date_of_birth


# Formulaire pour les inscriptions (Enrollment)
class EnrollmentForm(forms.ModelForm):
    """
    Formulaire pour inscrire un étudiant à un cours
    """
    class Meta:
        model = Enrollment
        fields = ['student', 'course', 'status', 'grade']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-control'}),
            'course': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'grade': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Note sur 20',
                'min': '0',
                'max': '20',
                'step': '0.5'
            })
        }
        labels = {
            'student': 'Étudiant',
            'course': 'Cours',
            'status': 'Statut',
            'grade': 'Note'
        }
    
    def clean_grade(self):
        """
        Valider que la note est entre 0 et 20
        """
        grade = self.cleaned_data.get('grade')
        if grade is not None:
            if grade < 0 or grade > 20:
                raise forms.ValidationError("La note doit être entre 0 et 20.")
        return grade


# Formulaire pour Course
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['code', 'title', 'description', 'credits', 'Teacher', 'is_active']
        widgets = {
            'code': forms.TextInput(attrs={'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4
            }),
            'credits': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'max': '6'
            }),
            'teacher': forms.Select(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'})
        }
