from django import forms
from events.models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description','date','location','capacity']
        widgets = {
            'date': forms.DateTimeFieldInput(attrs={'type': 'datetime-local'}),
        }