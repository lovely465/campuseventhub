from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect,, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Event, Registration

def event_list(request):
    events=Event.objects.all().order_by('date')
    return render(request, 'events/event_list.html', {'events':events})

@login_required
def register_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    Registration.objects.get_or_create(user=request.user, event=event)
    return redirect('user_dashboard')

