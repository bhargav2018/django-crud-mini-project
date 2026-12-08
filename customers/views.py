from django.shortcuts import render,redirect
from customers.forms import CustomerForm
from customers.models import Customer
# Create your views here.

def customer_register(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('customer_list')

    else:
        form = CustomerForm()

        return render(request,'customers/customer_form.html',{'form':form})


def customer_list(request):
    customers = Customer.objects.all()

    return render(request,'customers/customer_list.html',{'customers':customers})



def customer_update(request, id):
    customer = Customer.objects.get(id=id)

    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)

        if form.is_valid():
            form.save()
            return redirect('customer_list')

    else:
        form = CustomerForm(instance=customer)

    return render(request, 'customers/customer_form.html', {'form': form})

def customer_delete(request, id):
    if request.method == 'POST':
        customer = Customer.objects.get(id=id)
        customer.delete()

    return redirect('customer_list')