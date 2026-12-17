from django import forms
from .models import Participant


class ParticipantForm(forms.ModelForm):

    class Meta:
        model = Participant
        fields = ['name', 'email', 'age']
    def clean_age(self):
        age = self.cleaned_data['age']

        if age < 18:
            raise forms.ValidationError('Age must be 18 or above.')

        return age