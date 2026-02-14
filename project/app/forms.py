from django import forms
from app.models import *

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = '__all__'
        exclude=['posted_by']
