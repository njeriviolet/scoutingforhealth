from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from .models import Donation, Donor, Recipient

# --- NEW: Page views for GET requests ---
def donation_page(request):
    return render(request, 'donation.html')

def donor_page(request):
    return render(request, 'donoraccount.html')

def recipient_page(request):
    return render(request, 'recepientaccount.html')


# --- Existing POST handlers ---
@csrf_exempt
def donation_form(request):
    if request.method == 'POST':
        Donation.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            blood_group=request.POST.get('blood'),
            role=request.POST.get('role')
        )
        return HttpResponse("Donation submitted successfully ❤️")
    return HttpResponse("Send a POST request to submit a donation.")

@csrf_exempt
def donor_form(request):
    if request.method == 'POST':
        Donor.objects.create(
            last_donation=request.POST.get('lastDonation'),
            availability=request.POST.get('availability'),
            city=request.POST.get('city')
        )
        return HttpResponse("Donor submitted successfully ❤️")
    return HttpResponse("Send a POST request to submit donor info.")

@csrf_exempt
def recipient_form(request):
    if request.method == 'POST':
        Recipient.objects.create(
            hospital_name=request.POST.get('hospital'),
            units_needed=request.POST.get('units'),
            urgency_level=request.POST.get('urgency'),
            city=request.POST.get('city')
        )
        return HttpResponse("Recipient submitted successfully ❤️")
    return HttpResponse("Send a POST request to submit recipient info.")
