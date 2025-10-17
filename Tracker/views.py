from django.shortcuts import render, redirect
from .models import Food, Consume
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate , login , logout
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.urls import reverse

# Create your views here.

def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        print("posting")
        
        if User.objects.filter(username=username).exists():
            print("Already exists")
            messages.info(request, 'Username already taken')
            return redirect('/')
        
        user = User.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            username=username
        )
        
        user.set_password(password)
        user.save()
        
        user = authenticate(username=username, password=password)
        if user is not None:
            # Log in the user
            login(request, user)
            return redirect('/home/')

        
    
    return render(request, 'register.html')

def login_user(request):
    
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if not User.objects.filter(username = username).exists():
            messages.info(request, 'Invalid Username')
            return redirect('/login/')
        
        user = authenticate(username=username , password=password)
        
        if user is None:
            messages.error(request, 'Invalid username')
            return redirect('/login/')
        
        else:
            login(request,user)
            return redirect('/home/')
    
    return render(request , 'login.html')

@login_required(login_url="/" or "/login/")
def home(request):
    if request.method == "POST":
        food_consumed = request.POST['food_consumed']
        quantity = int(request.POST['quantity'])  # Get the quantity from the POST data
        consume = Food.objects.get(name=food_consumed)
        user = request.user

        existing_consume = Consume.objects.filter(user=user, food_consumed=consume).first()
        if existing_consume:
            # If it exists, update the quantity
            existing_consume.quantity += quantity
            existing_consume.save()
        else:
            # If it doesn't exist, create a new record
            Consume.objects.create(user=user, food_consumed=consume, quantity=quantity)

        messages.success(request, f'{quantity} {food_consumed}(s) added!')
        return redirect('/home/')# note:- Redirect to the home page after processing the form

    foods = Food.objects.all()
    consumed_food = Consume.objects.filter(user=request.user)

    # Aggregate consumed food
    consumed_food_aggregated = consumed_food.values('id','food_consumed__name').annotate(
        total_quantity=Sum('quantity'),
        total_carbs=Sum('quantity') * Sum('food_consumed__carbs'),
        total_protein=Sum('quantity') * Sum('food_consumed__protien'),
        total_fats=Sum('quantity') * Sum('food_consumed__fats'),
        total_calories=Sum('quantity') * Sum('food_consumed__calories')
    )

    return render(request, 'home.html', {
        'foods': foods,
        'consumed_food_aggregated': consumed_food_aggregated
    })



# def delete_consume(request, id):
#     consumed_food = Consume.objects.get(id=id)
#     if request.method == 'POST':
#         consumed_food.delete()
#         return redirect('/home')
#     return render(request, 'delete.html')
@login_required(login_url="/" or "/login/")
def delete_consume(request, id):
    try:
        consumed_food = Consume.objects.get(id=id)
    except Consume.DoesNotExist:
        messages.error(request, "Item not found.")
        return redirect('home')

    if request.method == 'POST':
        consumed_food.delete()
        messages.success(request, "Item deleted successfully.")
        return redirect('home')

    return render(request, 'delete.html', {'consumed_food': consumed_food})

def some_view(request, id):
    delete_url = reverse('delete_consume', args=[id])
    # Use this URL for redirection or other purposes
    
def logout_user(request):
    logout(request)
    print(User, "logout")
    return redirect('/')

