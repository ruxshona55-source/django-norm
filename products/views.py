from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import permission_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render,redirect
from django.urls import reverse_lazy


import products
from accounts.models import UserRoll
from accounts.utils import login_required_custom, is_poster, is_moderator
from .forms import ProductForm
from .models import Products, Status

# Create your views here.
"""
foydalanuvchidan kelgan http so'rovini qayta ishlovchi
 funksiya yoki sinf


"""


# def products_list(request):
#     product=Products.objects.all()
#     return render(request,'products/list.html',{'product':product})
#
# def products_list(request):
#     product = Products.objects.all()
#     return render(request, 'products_list.html', {'product': product})

from django.http import HttpResponse


def product_list(request):
    search=request.GET.get('search','')
    page = request.GET.get('page',1)
    # products=Products.objects.filter(is_active=True)
    products = Products.objects.all()
    if request.user.is_authenticated and request.user.role== UserRoll.POSTER:
        products=Products.objects.filter(created_by=request.user)
    elif request.user.is_authenticated and request.user.role== UserRoll.MODERATOR:
        products=Products.objects.filter(status=Status.DRAFT)
    else:
        products=products.filter(status=Status.PUBLISHED)
    if search:
        products = products.filter(Q(name__icontains=search) | Q(description__icontains=search))
    paginator = Paginator(products, 3)
    products = paginator.get_page(page)
    return render(request, 'products/list.html', {'products': products, 'search': search , 'page_per': int(page) - 1})
    # return HttpResponse("Product list")


# def product_detail(request, pk):
#     # productdetail=Products.objects.filter(pk=pk,is_active=True).first()
#     productdetail= Products.objects.filter(pk=pk).first()
#     return render(request, 'products/detail.html', {'productdetail': productdetail})
from django.shortcuts import render, get_object_or_404

def product_detail(request, pk):
    productdetail = get_object_or_404(Products, pk=pk)
    return render(request, 'products/detail.html', {
        'productdetail': productdetail
    })
@login_required
@permission_required('post.add_post')
def product_create_form(request):
    form = ProductForm()
    return render(request, 'products/create.html', {'form': form})

@login_required
@permission_required('post.add_post')
def product_create(request):
    form = ProductForm(request.POST)
    if form.is_valid():
        products=form.save(commit=False)
        products.created_by=request.user
        products.save()
        form.save()
        return redirect('product_list')
    return render(request, 'products/create.html', {'form': form})
    # data=request.POST
    # product=Products(name=data.get("name"),price=data.get("price"),description=data.get("description"))
    # product.save()
    # return redirect('product_list')

# @login_required
@is_poster
@permission_required('post.change_post')
def product_update_form(request, pk):
    products = Products.objects.filter(pk=pk).first()
    form = ProductForm(instance=products)
    return render(request, 'products/update.html', {'form': form, 'products': products})

# @login_required_custom
@is_poster
@permission_required('post.change_post')
def product_update(request, pk=None):
    products = Products.objects.filter(pk=pk).first()
    form = ProductForm(instance=products, data=request.POST)
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'products/update.html', {'form': form, 'products': products})


# @login_required_custom
@is_poster
@permission_required('post.delete_post')
def product_delete(request, pk=None):
    # Products.objects.filter(id=pk,is_active=True).update(is_active=False)
    Products.objects.filter(id=pk).delete()

    return render(request, 'products/detail.html')

@is_moderator
def product_published(request, pk):
    product=Products.objects.filter(pk=pk).first()
    product.status=Status.PUBLISHED
    product.save()
    return redirect('product_list')
