from django.shortcuts import render 
from django.http import HttpResponse, JsonResponse



# Create your views here.
def view1(request):
    print(request.method)
    return HttpResponse("hello world, i am from view1")
 
def view2(request):
    return HttpResponse("hello world, i am view2")

def view3(request):
    return HttpResponse("hello world, i am view3")

def view4(request):
    return JsonResponse ({"name": "CVGanesh","message":"how are you"})
def view5(request):
    return JsonResponse({
        "status": "success",
        "response":"welcome"
        })
    
def dynamicview(request):
    qp1=request.GET.get("name", 'world')
    return HttpResponse(f"hello {qp1}")

def personinfo(request):
    name = request.GET.get("name", "chiru")
    city = request.GET.get("city", "Guntur")
    role = request.GET.get("role", "MD")
    info = {
        "name": name, 
        "city": city, 
        "role": role
        }
    return JsonResponse({
        "status":"success",
        "data": info
        })
    
   
def movieinfo(request):
    Movie = request.GET.get("Movie", "chirutha")
    showtime = request.GET.get("Showtime", "3:00PM")
    Ticket_cost = request.GET.get("Ticket-cost", "300")
    Total_no_of_Tickets = request.GET.get("Total_no_of_Tickets", "3")
    Total_price = request.GET.get("Total_price", "900")
    info = {
        "Movie": Movie, 
        "Showtime": showtime, 
        "Ticket-cost": Ticket_cost,
        "Total_no_of_Tickets": Total_no_of_Tickets,
        "Total_price": Total_price
        ,
        }
    return JsonResponse({
        "status":"success",
        "data": info
        })
def temp1(request):
    return render(request, "./simple.html")   
    
    
    
