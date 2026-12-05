from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import ContactMessage, Crop, FieldPlot, UserProfile
from .validators import validate_profile_image


class CropForm(forms.ModelForm):
    class Meta:
        model = Crop
        fields = [
            'name',
            'crop_type',
            'season',
            'soil_type',
            'expected_yield',
            'water_requirement',
            'ideal_temp',
            'image_url',
            'description',
            'is_featured',
        ]
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Basmati Rice (Pusa 1121)',
            }),
            'crop_type': forms.Select(attrs={'class': 'form-select'}),
            'season': forms.Select(attrs={'class': 'form-select'}),
            'soil_type': forms.Select(attrs={'class': 'form-select'}),
            'expected_yield': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 4.8 tons/hectare',
            }),
            'water_requirement': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. High (1,100–1,400 mm)',
            }),
            'ideal_temp': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 22°C – 32°C',
            }),
            'image_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Optional Unsplash photo URL (auto-assigned if blank)',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe cultivation practices, agronomic notes, and yield optimization...',
            }),
            'is_featured': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'name': 'Crop Name',
            'crop_type': 'Crop Type',
            'season': 'Season',
            'soil_type': 'Soil Type',
            'expected_yield': 'Expected Yield',
            'water_requirement': 'Water Requirement',
            'ideal_temp': 'Ideal Temperature',
            'image_url': 'Photograph URL (Optional)',
            'description': 'Description',
            'is_featured': 'Feature on Homepage & Crop Showcase',
        }


class FarmerSignupForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=60,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First name'}),
    )
    last_name = forms.CharField(
        max_length=60,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last name'}),
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'you@farmdomain.org'}),
    )

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Choose a unique username',
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Create a strong password',
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm your password',
        })

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('An account with this email address already exists.')
        return email


class FarmerLoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your username',
            'autofocus': True,
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your password',
        })
    )


class FieldPlotForm(forms.ModelForm):
    class Meta:
        model = FieldPlot
        fields = ['plot_name', 'location', 'area_hectares', 'crop', 'irrigation_method', 'soil_moisture_pct', 'status']
        widgets = {
            'plot_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. North Terrace Plot B'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Green Valley Sector 4'}),
            'area_hectares': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '0.1'}),
            'crop': forms.Select(attrs={'class': 'form-select'}),
            'irrigation_method': forms.Select(attrs={'class': 'form-select'}),
            'soil_moisture_pct': forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'max': '100'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class UserProfileForm(forms.ModelForm):
    avatar = forms.ImageField(
        required=False,
        validators=[validate_profile_image],
        widget=forms.ClearableFileInput(attrs={
            'class': 'form-control',
            'accept': '.jpg,.jpeg,.png,image/jpeg,image/png',
        }),
        help_text='Accepted formats: JPG, JPEG, PNG (max 2 MB).',
    )

    class Meta:
        model = UserProfile
        fields = ['avatar', 'location', 'specialty', 'bio']
        widgets = {
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Nashik, Maharashtra',
            }),
            'specialty': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Organic Farming & Drip Irrigation',
            }),
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Tell the community about your farm, crops, or research focus...',
            }),
        }

    def clean_avatar(self):
        avatar = self.cleaned_data.get('avatar')
        if avatar:
            validate_profile_image(avatar)
        return avatar


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your full name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'you@example.org'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'How can our agronomy team help?'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Write your inquiry or feedback...'}),
        }

