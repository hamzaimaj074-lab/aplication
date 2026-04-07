from django.shortcuts import render
from django.http import JsonResponse
import time

# MUST BE OUTSIDE ALL FUNCTIONS
live_data = {
    "temp": "--",
    "hum": "--",
    "time": "No Data",
    "last_update": 0
}


def home(request):
    return render(request, 'home.html')


def update_sensor_data(request):
    global live_data
    live_data["temp"] = request.GET.get('t', '--')
    live_data["hum"] = request.GET.get('h', '--')
    live_data["time"] = time.strftime('%H:%M:%S')
    live_data["last_update"] = time.time()
    return JsonResponse({'status': 'ok'})


def get_latest_data(request):
    global live_data
    # Check if we have received data in the last 15 seconds
    is_active = (time.time() - live_data["last_update"]) < 15 if live_data["last_update"] != 0 else False

    return JsonResponse({
        'temp': live_data["temp"],
        'hum': live_data["hum"],
        'time': live_data["time"],
        'status': 'live' if is_active else 'stale'
    })