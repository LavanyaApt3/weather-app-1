from django.shortcuts import render
import requests

# Create your views here.
def index(request):
   city=request.GET.get('city')

   api_key = '4dda8907e32bce4af9f65959b86bce04'

   api_url=f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'

   print(api_url)

   api=requests.get(api_url).json()
   temperature=api['main']['temp']
   country=api['sys']['country']
   city=api['name']

   return render(request,'index.html',{'tempareture':temperature,'country':country,'city':city})