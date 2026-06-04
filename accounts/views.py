from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import redirect, render
from django_ratelimit.decorators import ratelimit
from .forms import SignUpForm

@ratelimit(key='ip', rate='5/m', method='POST', block=True)
def register(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data['email']
            user.save()
            login(request, user)
            messages.success(request, 'تم إنشاء حسابك بنجاح. مرحبًا بك في Majestik Languages.')
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'accounts/register.html', {'form': form})
