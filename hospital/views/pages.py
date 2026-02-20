from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from medconnect.utils import login_required_popup

@login_required_popup
def hospital_search_page(request):
    return render(request, "hospital/search.html")

@login_required_popup
def hospital_detail_page(request, hospital_id):
    return render(request, "hospital/detail.html")
