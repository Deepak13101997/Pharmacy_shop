from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import UserRegisterForm, ProductForm
from .models import Product, Category, Cart
from django.contrib import messages
from django.http import JsonResponse
import json

def home(request):
    products = Product.objects.filter()
    return render(request,'shop/index.html',{'products':products})

# REGISTER
def register(request):
    form = UserRegisterForm()
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            print("FORM VALID")
            form.save()
            return redirect('login')
        else:
            print("FORM NOT VALID", form.errors)
    return render(request, 'shop/register.html', {'form': form})


# LOGIN (SINGLE PAGE)
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)

            if user.user_type == 'owner':
                return redirect('home')
            else:
                return redirect('home')
        else:
             messages.error(request, "Invalid username or password")

    return render(request, 'shop/login.html')

def logout_page(request):
    if request.user.is_authenticated:
        logout(request)
        messages.success(request,"User Account has been logout Succesfully..!")
    return redirect('/')

def collections(request):
    category=Category.objects.filter(status=0)
    return render(request,'shop/collections.html',{'Category':category})

def collectionsview(request,name):
    if(Category.objects.filter(name=name,status=0)):
       products = Product.objects.filter(category__name=name)
       return render(request,'shop/products/index.html',{'products':products,"category_name":name})
    else:
        messages.warning(request,"No Suck Catagory Found")
        return redirect('collections')

def cart_page(request):
    if request.user.is_authenticated:
        cart = Cart.objects.filter(user=request.user)
        return render(request,"shop/product/cart.html",{"cart":cart})
    else:
        return redirect('/')


def remove_cart(request,cid):
    cartitem = Cart.objects.get(id=cid)
    cartitem.delete()
    return redirect("/cart")

# OWNER DASHBOARD (ONLY HIS PRODUCTS)
def owner_dashboard(request):
    products = Product.objects.filter(vendor=request.user)
    return render(request, 'shop/product/owner_dashboard.html', {'products': products})


# ADD PRODUCT (OWNER ONLY)
def add_product(request):
    form = ProductForm()
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.vendor = request.user
            product.save()
            return redirect('owner_dashboard')
    return render(request, 'shop/product/add_product.html', {'form': form})


# CUSTOMER DASHBOARD (ALL PRODUCTS)
def customer_dashboard(request):
    products = Product.objects.all()
    return render(request, 'shop/product/customer_dashboard.html', {'products': products})


# ADD TO CART
def add_to_cart(request):

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':

        if request.user.is_authenticated:

            data = json.load(request)
            product_qty = int(data['Product_qty'])
            product_id = data['pid']

            product_status = Product.objects.get(id=product_id)

            if product_status:

                if Cart.objects.filter(user=request.user, product_id=product_id):

                    return JsonResponse({'status':'Product Already in Cart'}, status=200)

                else:

                    if product_status.quantity >= product_qty:

                        Cart.objects.create(
                            user=request.user,
                            product_id=product_id,
                            product_qty=product_qty
                        )

                        return JsonResponse({'status':'Product Added to Cart'}, status=200)

                    else:
                        return JsonResponse({'status':'Product Stock Not Available'}, status=200)

        else:
            return JsonResponse({'status':'Login to Add Cart'}, status=200)

    else:
        return JsonResponse({'status':'Invalid Access'}, status=200)

def product_details(request,cname,pname):
    if(Category.objects.filter(name=cname,status=0)):
        if(Product.objects.filter(name=pname,status=0)):
          products=Product.objects.filter(name=pname,status=0).first()
          return render(request,'shop/products/product_detail.html',{'products':products})
        else:
            messages.warning(request,"No Suck Catagory Found")
            return redirect('collections')
    else:
        messages.warning(request,"No Suck Catagory Found")
        return redirect('shop/collections')