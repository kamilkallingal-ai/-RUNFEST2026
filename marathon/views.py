from django.shortcuts import render,redirect,get_object_or_404
from .models import Participant
from django.contrib import messages
from django.contrib.auth.decorators import permission_required,login_required
from .forms import ParticipantForm
from django.views.generic import TemplateView
from django.views import View

class AboutView(TemplateView):
    template_name = 'about.html'

class HomeView(View):
    def get(self, request):
        return render(request, 'home.html')

@login_required
@permission_required('marathon.view_participant', raise_exception=True)
def participants(request):

    search_query = request.GET.get('search')

    if search_query:
        all_participants = Participant.objects.filter(
            name__icontains=search_query
        ).values('id', 'name')
    else:
        all_participants = Participant.objects.values('id', 'name')

    return render(request, 'participants.html', {
        'participants': all_participants
    })
@permission_required('marathon.add_participant', raise_exception=True)
def add_participant(request):
    return render(request, 'add_participant.html')

def update_participant(request, participant_id):

    participant = get_object_or_404(Participant, id=participant_id)

    if request.method == 'POST':

        participant.name = request.POST.get('name')
        participant.email = request.POST.get('email')
        participant.age = request.POST.get('age')

        participant.save()

        return redirect('participants')

    return render(request, 'update_participant.html', {
        'participant': participant
    })
def delete_participant(request, participant_id):

    participant = get_object_or_404(Participant, id=participant_id)

    if request.method == 'POST':
        participant.delete()
        return redirect('participants')

    return render(request, 'delete_participant.html', {
        'participant': participant
    })
def register_with_modelform(request):

    if request.method == 'POST':
        form = ParticipantForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('participants')

    else:
        form = ParticipantForm()

    return render(request, 'register_modelform.html', {
        'form': form
    })
    
class RegisterView(View):

    def get(self, request):
        return render(request, 'register.html')

    def post(self, request):
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')

        # Name validation
        if not name:
            return render(request, 'register.html', {
                'error': 'Name is required!',
                'name': name,
                'email': email,
                'age': age
            })

        # Email validation
        if not email or '@' not in email:
            return render(request, 'register.html', {
                'error': 'Please enter a valid email address!',
                'name': name,
                'email': email,
                'age': age
            })

        # Age validation
        try:
            age = int(age)

            if age < 18:
                return render(request, 'register.html', {
                    'error': 'Age must be 18 or above!',
                    'name': name,
                    'email': email,
                    'age': age
                })

        except (ValueError, TypeError):
            return render(request, 'register.html', {
                'error': 'Please enter a valid number for age!',
                'name': name,
                'email': email,
                'age': age
            })

        # Save participant
        Participant.objects.create(
            name=name,
            email=email,
            age=age
        )

        messages.success(
            request,
            'YOUR MARATHON REGISTRATION WAS SUCCESSFUL..!'
        )

        return redirect('home')