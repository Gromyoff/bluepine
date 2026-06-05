from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category  

def index(request): 
    search_query = request.GET.get('search', '')
    category_id = request.GET.get('category')    # Узнаем, какую категорию выбрал пользователь 

    products = Product.objects.all()
    if search_query:
        products = products.filter(name__icontains=search_query)
    if category_id:
        products = Product.objects.filter(category_id=category_id)
   
    categories = Category.objects.all()
    
    return render(request, 'shop/index.html', {'products': products, 'categories': categories})     # Передаем всё это в наш HTML-шаблон


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    categories = Category.objects.all()
    return render(request, 'shop/product_detail.html', {
        'product': product, 
        'categories': categories
 })

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    return redirect('index')

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)
    
    if product_id_str in cart:
        if cart[product_id_str] > 1:
            cart[product_id_str] -= 1
        else:
            del cart[product_id_str] # Если товар 1, то при нажатии "-" удаляем его совсем
            
    request.session['cart'] = cart
    return redirect(request.META.get('HTTP_REFERER', 'index'))



def about(request):
       return render(request, 'shop/about.html')

def contact(request):
       return render(request, 'shop/contact.html')

