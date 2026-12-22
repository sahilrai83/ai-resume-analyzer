from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import ProfileForm, RegisterForm, UserForm
from .models import Profile


def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        Profile.objects.create(user=user)
        login(request, user)
        return redirect("dashboard")
    return render(request, "form.html", {"title": "Create account", "forms": [form], "action": "Create account"})


@login_required
def profile(request):
    obj, _ = Profile.objects.get_or_create(user=request.user)
    data = request.POST or None
    forms_ = [UserForm(data, instance=request.user), ProfileForm(data, instance=obj)]
    if request.method == "POST" and all([f.is_valid() for f in forms_]):
        for f in forms_:
            f.save()
        messages.success(request, "Profile saved.")
        return redirect("profile")
    return render(request, "form.html", {"title": "Your profile", "forms": forms_,
                                         "action": "Save profile", "is_profile": True})
