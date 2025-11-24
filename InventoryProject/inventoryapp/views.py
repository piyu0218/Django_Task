from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Supplier, Product, Order
from .forms import CategoryForm, SupplierForm, ProductForm, OrderForm

# CATEGORY CRUD
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'inventoryapp/category_list.html', {'categories': categories})

def category_create(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'inventoryapp/category_form.html', {'form': form})

def category_update(request, id):
    category = get_object_or_404(Category, id=id)
    form = CategoryForm(request.POST or None, instance=category)
    if form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'inventoryapp/category_form.html', {'form': form})

def category_delete(request, id):
    category = get_object_or_404(Category, id=id)
    if request.method == 'POST':
        category.delete()
        return redirect('category_list')
    return render(request, 'inventoryapp/category_confirm_delete.html', {'category': category})


# SUPPLIER CRUD
def supplier_list(request):
    suppliers = Supplier.objects.all()
    return render(request, 'inventoryapp/supplier_list.html', {'suppliers': suppliers})

def supplier_create(request):
    form = SupplierForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('supplier_list')
    return render(request, 'inventoryapp/supplier_form.html', {'form': form})

def supplier_update(request, id):
    supplier = get_object_or_404(Supplier, id=id)
    form = SupplierForm(request.POST or None, instance=supplier)
    if form.is_valid():
        form.save()
        return redirect('supplier_list')
    return render(request, 'inventoryapp/supplier_form.html', {'form': form})

def supplier_delete(request, id):
    supplier = get_object_or_404(Supplier, id=id)
    if request.method == 'POST':
        supplier.delete()
        return redirect('supplier_list')
    return render(request, 'inventoryapp/supplier_confirm_delete.html', {'supplier': supplier})


# PRODUCT CRUD
def product_list(request):
    products = Product.objects.select_related('category', 'supplier')
    return render(request, 'inventoryapp/product_list.html', {'products': products})

def product_create(request):
    form = ProductForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'inventoryapp/product_form.html', {'form': form})

def product_update(request, id):
    product = get_object_or_404(Product, id=id)
    form = ProductForm(request.POST or None, instance=product)
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'inventoryapp/product_form.html', {'form': form})

def product_delete(request, id):
    product = get_object_or_404(Product, id=id)
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
    return render(request, 'inventoryapp/product_confirm_delete.html', {'product': product})


# ORDER CRUD
def order_list(request):
    orders = Order.objects.select_related('product')
    return render(request, 'inventoryapp/order_list.html', {'orders': orders})

def order_create(request):
    form = OrderForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('order_list')
    return render(request, 'inventoryapp/order_form.html', {'form': form})

def order_delete(request, id):
    order = get_object_or_404(Order, id=id)
    if request.method == 'POST':
        order.delete()
        return redirect('order_list')
    return render(request, 'inventoryapp/order_confirm_delete.html', {'order': order})
