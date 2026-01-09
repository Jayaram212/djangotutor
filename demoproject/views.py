from django.http import HttpResponse
from django.http import JsonResponse
from django.shortcuts import render
def About_page(request):
        return HttpResponse("Hello Jayaram")
def shoppping_page(request):
        data={"city":"Hyderabad","temperature":"30C","condition":"Sunny"}
        return JsonResponse(data)
#html page
def showing_html(request):
        return render(request,"home.html")

def story_page(request):
        return render(request,"story.html")
