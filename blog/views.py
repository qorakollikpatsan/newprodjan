from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Post, Feedback, Familyam, Adress, Postlar
from .forms import FeedbackForm


@login_required(login_url='login')
def home(request):
    posts = Post.objects.all()
    return render(request, 'home.html', {'posts': posts})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


@login_required(login_url='login')
def profile(request):
    return render(request, 'profile.html', {'user': request.user})


@login_required(login_url='login')
def familyam(request):
    data = Familyam.objects.all()
    return render(request, 'familyam.html', {'familyam': data})


@login_required(login_url='login')
def adress(request):
    data = Adress.objects.all()
    return render(request, 'adress.html', {'adress': data})


@login_required(login_url='login')
def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, 'post_detail.html', {'post': post})


def feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            request.session['user_name'] = form.cleaned_data.get('name')
            form.save()
            return redirect('thanks')
    else:
        form = FeedbackForm()
    return render(request, 'feedback.html', {'form': form})


def thanks(request):
    name = request.session.get('user_name')
    return render(request, 'thanks.html', {'name': name})

