from django.shortcuts import render, redirect, get_object_or_404
from .forms import DonorForm, BloodRequestForm
from .models import Donor, BloodRequest
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


# Home Page
def home(request):
    return render(request, 'portal/home.html')

# Donor Registration View
def register_donor(request):
    if request.method == 'POST':
        form = DonorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = DonorForm()
    return render(request, 'portal/donor_form.html', {'form': form})

# Blood Request View + Donor Filter
def request_blood(request):
    donors = []
    if request.method == 'POST':
        form = BloodRequestForm(request.POST)
        if form.is_valid():
            form.save()
            city = form.cleaned_data['city']
            blood_group = form.cleaned_data['blood_group_needed']
            donors = Donor.objects.filter(city__icontains=city, blood_group=blood_group, available=True)
    else:
        form = BloodRequestForm()
    return render(request, 'portal/request_form.html', {'form': form, 'donors': donors})

# ✅ Donors List Page
def donor_list(request):
    donors = Donor.objects.all()
    return render(request, 'portal/donor_list.html', {'donors': donors})

# ✅ Donor Details Page
def donor_detail(request, donor_id):
    donor = get_object_or_404(Donor, id=donor_id)
    return render(request, 'portal/donor_detail.html', {'donor': donor})
