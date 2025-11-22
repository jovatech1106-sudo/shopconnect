from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Product

# -----------------------------
# User Authentication Views
# -----------------------------

def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})

def register_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')  # ✅ Confirm password

        # Check if passwords match
        if password != confirm_password:
            error = "Passwords do not match!"
        else:
            # Check if username already exists
            if User.objects.filter(username=username).exists():
                error = "Username already exists!"
            else:
                # Create new user
                User.objects.create_user(username=username, password=password)
                return redirect('login')  # Redirect to login after successful registration

    return render(request, 'register.html', {'error': error})

def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            error = "Invalid username or password!"

    return render(request, 'login.html', {'error': error})

def logout_view(request):
    logout(request)
    return redirect('login')


# -----------------------------
# Product Views
# -----------------------------

def dashboard(request):
    # Only logged-in users can see dashboard
    if not request.user.is_authenticated:
        return redirect('login')

    products = Product.objects.all()
    return render(request, 'dashboard.html', {'products': products})

def add_product(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        name = request.POST['name']
        description = request.POST['description']
        price = request.POST['price']
        image = request.FILES.get('image')

        Product.objects.create(
            name=name,
            description=description,
            price=price,
            image=image
        )
        return redirect('dashboard')

    return render(request, 'products/add_product.html')

def about(request):
    return render(request, 'about.html')