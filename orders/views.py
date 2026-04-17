from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .models import Order

@login_required
def order_list(request):
    return render(request, 'orders/order_list.html')

class OrderCreateView(CreateView):
    model = Order
    template_name = 'orders/order_form.html'
    fields = ['order_number', 'delivery_date', 'status', 'pickup_point']
    succes_url = reverse_lazy('orders:order_list')
    def form_valid(self, form):
        form.instance.customer = self.request.user
        return super().form_valid(form)


