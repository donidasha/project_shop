from django.shortcuts import render
from django.http import HttpResponse
from .models import Item, ShoppingCartItem
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth import get_user_model
from .forms import RegisterForm

CART_SESSION_ID = 'cart'
User = get_user_model()

def home(request):
    return render(request, "home.html")

def item_list(request):
    items = Item.objects.all()
    return render(request, "item_list.html", {'items': items})
    

def item_detail(request, item_id):
    item = Item.objects.get(id=item_id)
    return render(request, "item_detail.html", {"item":item})
    



    
def add_to_cart(request,item_id):
    item = Item.objects.get(id=item_id)
    cart_item, created = ShoppingCartItem.objects.get_or_create(user=request.user, item=item)
    if not created:
        cart_item.quantity +=1
        cart_item.save()
    return redirect("item_list")

def shopping_cart(request):
    
    cart_items = ShoppingCartItem.objects.all()
    cart_items = cart_items.filter(user=request.user)
    total = 0
    for item in cart_items:
        total += item.item.price * item.quantity
        
    if request.method == 'POST':
        post = request.POST
        
        for k,v in post.items():
            print(k,v)
            if k.startswith("qt"):
                pid = k.split("-")[1]
                value = int(v)
                print(value)
                
                dict(cart_items[pid]) == value
                print(cart_items[pid])
    return render(request, "shopping_cart.html", {'cart_items': cart_items, 'total' : total})

def _get_card(session):
    cart = session.get(CART_SESSION_ID)
    if cart is None:
        cart = {}
        session[CART_SESSION_ID] = cart
        session.modified = True
    return cart

def _save_cart(session, cart):
    session[CART_SESSION_ID] = cart
    session.modified = True
    
def cart_view(request):
    cart = _get_card(request.session)
    if request.method == 'POST':
        update = False
        for key, value in request.POST.items():
            if key.startswith('qty-'):
                pid = key.split('-', 1)[1]
                try:
                    qty = int(value)
                except (ValueError, TypeError):
                    continue
                if qty <= 0:
                    cart.pop(pid, None)
                else:
                    cart[pid] = qty
                updated = True
        if request.POST.get('remove')
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form':form})

