# from django.shortcuts import render

# Create your views here.

# from django.http import HttpResponse

# def home(request):
#     return HttpResponse("Welcome Mahesh 🚀 Django is working!", request)

# import requests
# from django.shortcuts import render

# def home(request):
#     weather_data = None

#     if request.method == "POST":
#         city = request.POST.get("city")
#         api_key = "7ff81566100293267f5a3f48dd552730"

#         url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
#         response = requests.get(url)
#         data = response.json()

#         if response.status_code == 200:
#             weather_data = {
#                 "city": city,
#                 "temperature": data["main"]["temp"],
#                 "description": data["weather"][0]["description"],
#                 "humidity": data["main"]["humidity"],
#                 "icon": data["weather"][0]["icon"],
# }

#     return render(request, "home.html", {"weather": weather_data})



import requests
from django.shortcuts import render
from django.conf import settings

def home(request):
    weather_data = None
    forecast_list = []

    if request.method == "POST":
        city = request.POST.get("city")
        api_key = settings.WEATHER_API_KEY

        # Current Weather
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            weather_data = {
                "city": city,
                "temperature": data["main"]["temp"],
                "description": data["weather"][0]["description"],
                "humidity": data["main"]["humidity"],
                "icon": data["weather"][0]["icon"],
            }

        # 5 Day Forecast
        forecast_url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"
        forecast_response = requests.get(forecast_url)
        forecast_data = forecast_response.json()

        if forecast_response.status_code == 200:
            for item in forecast_data["list"][::8]:
                forecast_list.append({
                    "date": item["dt_txt"].split(" ")[0],
                    "temp": item["main"]["temp"],
                    "icon": item["weather"][0]["icon"],
                })

    return render(request, "home.html", {
        "weather": weather_data,
        "forecast": forecast_list
    })