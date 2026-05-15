from django.shortcuts import render,redirect,get_object_or_404
from .models import Category,Products
from django.db.models import Q,Max,Min,Sum,Avg,Count

def products(request):
    q=request.GET.get('q','').strip()
    product=Products.objects.select_related('category')
    if q:
        product=product.filter(
            Q(name__icontains=q)|
            Q(category__name__icontains=q)
        )

    stats=product.aggregate(
        product_cnt=Count('id'),
        expensive_product=Max('price'),
        cheap_product=Min('price'),
        avg_products=Avg('price'),
    )
    print(stats)
    return render(request,'products.html',{
        "products":product,
        "stats":stats
        })

def categories(request):
    q=request.GET.get('q','').strip()
    category=Category.objects.all()
    if q:
        category=category.filter(name__icontains=q)
    return render(request,'categories.html',{'categories':category})

def create_product(request):
    category=Category.objects.all()
    if request.method=="POST":
        name=request.POST['name']
        price=request.POST['price']
        category_id=request.POST['category']
        image=request.FILES.get('image')
        
        Products.objects.create(
            name=name,
            price=price,
            category_id=category_id,
            image=image
        )
        return redirect('/')
    return render(request,'create_product.html',{"categories":category})

def create_category(request):
    category=Category.objects.all()
    if request.method=="POST":
        name=request.POST['name']
        
        Category.objects.create(
            name=name
        )
        return redirect('categories')
    return render(request,'create_category.html',{"categories":category})

def update_product(request,id):
    product=get_object_or_404(Products,id=id)
    if request.method=="POST":
        name=request.POST['name']
        price=request.POST['price']
        if request.FILES.get('image'):
            product.image = request.FILES['image']

        product.name=name
        product.price=price

        product.save()

        return redirect('products')
    return render(request,'update_product.html',{"product":product})

def update_category(request,id):
    category=get_object_or_404(Category,id=id)
    if request.method=="POST":
        name=request.POST['name']
        
        category.name=name

        category.save()

        return redirect('categories')
    return render(request,'update_category.html',{"category":category})
        
def delete_product(request,id):
    product=get_object_or_404(Products,id=id)
    if request.method=='POST':
        product.delete()
        return redirect('products')
    return render(request,'delete_product.html',{'product':products})
    
def delete_category(request,id):
    category=get_object_or_404(Category,id=id)
    if request.method=='POST':
        category.delete()
        return redirect('categories')
    return render(request,'delete_category.html',{'category':category})
