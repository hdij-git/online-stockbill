from django.shortcuts import render
from rest_framework import generics
from .models import Product,SaleInvoice,PurchaseInvoice
from .serializers import ProductSerialiser,SaleInvoiceSerializer,PurchaseInvoiceSerializer
from django.contrib.auth.decorators import login_required
# Create your views here.

class ProductList(generics.ListCreateAPIView):
    queryset=Product.objects.all()
    serializer_class=ProductSerialiser



class SaleInvoiceList(generics.ListCreateAPIView):
    queryset=SaleInvoice.objects.all()
    serializer_class=SaleInvoiceSerializer

    def perform_create(self, serializer):
        serializer.save(employee=self.request.user)

class PurchaseInvoiceList(generics.ListCreateAPIView):
    queryset=PurchaseInvoice.objects.all()
    serializer_class=PurchaseInvoiceSerializer

    def perform_create(self, serializer):
        serializer.save(employee=self.request.user)

@login_required
def dashboard(request):
    products_count = Product.objects.count()
    product_lose=Product.objects.filter(quantity__lt=5).count()
    salesInvoice_count=SaleInvoice.objects.count()
    Sales_total=sum(inv.total for inv in SaleInvoice.objects.all())
    return render(request, 'shop/dashboard.html', {
        'products_count': products_count,
        'low_stock_count':product_lose,
        'sales_invoice_count':salesInvoice_count,
        'sales_total':Sales_total
    })