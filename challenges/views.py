from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect, HttpResponseBadRequest
from django.urls import reverse
# from django.template.loader import render_to_string

monthly_challenges = {
    'january': "Start a new hobby",
    'february': "Read a book a week",
    'march': "Go vegan for the month",
    'april': "Learn a new language",
    'may': "Exercise daily",
    'june': "Practice mindfulness",
    'july': "Volunteer for a cause",
    'august': "Try a new recipe every day",
    'september': "Write a short story",
    'october': "Take a photo every day",
    'november': "Practice gratitude",
    'december': "Declutter your space"
}

def index(request):
    # list_items = ""
    months = list(monthly_challenges.keys())
    # for month in months:
    #     month_path = reverse("month-challenge", args=[month])
    #     month_capitalized = month.capitalize()
    #     list_items += f"<li><a href={month_path}>{month_capitalized}</a></li>"
    return render(request, "challenges/index.html", {"months":months})


def monthly_challenge_by_num(request, month):
    if month>len(monthly_challenges):
        return HttpResponseBadRequest(f"{month } is not a valid month")
    months = list(monthly_challenges.keys())
    month = month - 1
    month = months[month]
    redirect_path = reverse("month-challenge", args=[month])
    return HttpResponseRedirect(redirect_path)


def monthly_challenge(request, month):
    challenge_text = monthly_challenges.get(month,"choose a valid month")
    return render(request,"challenges/challenge.html",{
        "current_month": month,
        "text": challenge_text

    })
    #return HttpResponse(render_to_string("challenges/challenge.html"))
    #return HttpResponse(monthly_challenges.get(month,"choose a valid month"))