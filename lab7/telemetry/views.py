from django.shortcuts import render

# Create your views here.
import random
from django.shortcuts import render
from django.http import JsonResponse

def dashboard(request):
    #main HTML
    return render(request, 'telemetry/index.html')

def test_gps(request):
    # Simulation Slave response (GPS)
    lat = round(random.uniform(50.4, 50.5), 6)
    lon = round(random.uniform(30.4, 30.5), 6)
    return JsonResponse({'status': 'ok', 'lat': lat, 'lon': lon})

def test_azimuth(request):
    # Simulation Slave response (azimuth)
    azimuth = round(random.uniform(0, 360), 2)
    return JsonResponse({'status': 'ok', 'azimuth': azimuth})

def connect(request):
    # return 0
    return JsonResponse({'status': 'connected'})

def disconnect(request):
    return JsonResponse({'status': 'disconnected'})