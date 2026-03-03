from django.contrib import messages
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from dashboard.models import Item
from decimal import Decimal, InvalidOperation

# -------------------------------
# Dashboard
# -------------------------------
@login_required(login_url='login')
def dashboard(request):
    items = Item.objects.all()
    return render(request, 'dashboard.html', {'items': items})

# -------------------------------
# Add Item
# -------------------------------
def add_item(request):
    if request.method == 'POST':
        image = request.FILES.get('image')
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        category = request.POST.get('category', '').strip()
        date = request.POST.get('date') or None

        # Convert price safely
        price_input = request.POST.get('price', '').strip()
        try:
            price = Decimal(price_input) if price_input else None
        except InvalidOperation:
            price = None
            messages.warning(request, "Invalid price entered. Setting price to None.")

        Item.objects.create(
            image=image,
            title=title,
            description=description,
            category=category,
            price=price,
            date=date
        )
        return redirect('dashboard')

    return render(request, 'add_item.html')

# -------------------------------
# Update Item
# -------------------------------
def update_item(request, id):
    item = get_object_or_404(Item, id=id)
    if request.method == 'POST':
        if request.FILES.get('image'):
            item.image = request.FILES.get('image')
        item.title = request.POST.get('title', '').strip()
        item.description = request.POST.get('description', '').strip()
        item.category = request.POST.get('category', '').strip()
        item.date = request.POST.get('date') or None

        price_input = request.POST.get('price', '').strip()
        try:
            item.price = Decimal(price_input) if price_input else None
        except InvalidOperation:
            item.price = None
            messages.warning(request, "Invalid price entered. Setting price to None.")

        item.save()
        return redirect('dashboard')

    return render(request, 'update_item.html', {'item': item})

# -------------------------------
# Delete Item
# -------------------------------
def delete_item(request, id):
    item = get_object_or_404(Item, id=id)
    if request.method == 'POST':
        item.delete()
    return redirect('dashboard')

# -------------------------------
# Signup
# -------------------------------
def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect('dashboard')

    return render(request, 'signup.html')

# -------------------------------
# Login
# -------------------------------
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, 'login.html')