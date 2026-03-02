from django.shortcuts import render, redirect, get_object_or_404
from dashboard.models import Item
from decimal import Decimal, InvalidOperation

# Dashboard view
def dashboard(request):
    items = Item.objects.all()
    return render(request, 'dashboard.html', {'items': items})

# Add item view
def add_item(request):
    if request.method == 'POST':
        image = request.FILES.get('image')
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        category = request.POST.get('category', '').strip()
        date = request.POST.get('date') or None

        # Safely convert price to Decimal
        price_input = request.POST.get('price', '').strip()
        try:
            price = Decimal(price_input) if price_input else None
        except InvalidOperation:
            price = None  # or handle error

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

# Update item view
def update_item(request, id):
    item = get_object_or_404(Item, id=id)
    if request.method == 'POST':
        if request.FILES.get('image'):
            item.image = request.FILES.get('image')
        item.title = request.POST.get('title', '').strip()
        item.description = request.POST.get('description', '').strip()
        item.category = request.POST.get('category', '').strip()
        item.date = request.POST.get('date') or None

        # Safely convert price to Decimal
        price_input = request.POST.get('price', '').strip()
        try:
            item.price = Decimal(price_input) if price_input else None
        except InvalidOperation:
            item.price = None

        item.save()
        return redirect('dashboard')
    return render(request, 'update_item.html', {'item': item})

def delete_item(request, id):
    item = get_object_or_404(Item, id=id)

    if request.method == "POST":
        item.delete()
        return redirect("dashboard")
    return redirect("dashboard")


