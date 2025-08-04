from django.shortcuts import render,redirect
from .models import Information
from django.http import HttpResponse

def create(request):
    if request.method == "POST":
        full_name = request.POST['full_name']
        email = request.POST['email']
        phone = request.POST['phone']
        dob = request.POST['dob']
        gender = request.POST['gender']
        address = request.POST['address']

        print(full_name)
        print(email)
        print(phone)
        print(dob)
        print(gender)
        print(address)

        record = Information(
            full_name=full_name,
            email=email,
            phone=phone,
            dob=dob,
            gender=gender,
            address=address
        )
        record.save()
        # if record:
            # messages.success(request, "New Data Insert")
        return redirect('records')
    # return render(request, 'crud/create.html', {'message': 'Record saved successfully!'})

    return render(request, 'crud/create.html')


def records(request):
    all_data = Information.objects.all()
    return render(request, 'crud/records.html', {'records': all_data})

def delete (request , id):
    info_obj = Information.objects.get(id=id)
    info_obj.delete()
    # return HttpResponse("Data Deleted !")
    return redirect('records')


def update( request,id):
    info_obj = Information.objects.get(id=id)
    if request.method == "POST":
        full_name = request.POST['full_name']
        email = request.POST['email']
        phone = request.POST['phone']
        dob = request.POST['dob']
        gender = request.POST['gender']
        address = request.POST['address']

        info_obj.full_name=full_name
        info_obj.email=email
        info_obj.phone=phone
        info_obj.dob=dob
        info_obj.gender=gender
        info_obj.address=address
        info_obj.save()
    
        return redirect('records')
    
    context = {
        "data": info_obj
    }
    return render (request, "crud/update.html", context)