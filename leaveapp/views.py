from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Leave


def homepage(request):
    return render(request, 'homepage.html')
def employee_login(request):
    return render(request, 'employeelogin.html')


def employeeloginprocess(request):
    Username = request.POST.get('text1')
    Password = request.POST.get('text2')
    if Username == 'user' and Password == 'user123':
        return render(request, 'user.html')
    return HttpResponse('Invalid username or password.')
        

def applyleave(request):
    return render(request, 'applyleave.html')


def applyleaveprocess(request):
    employee_name = request.POST.get('text1')
    employee_id = request.POST.get('text2')
    leave_type = request.POST.get('text3')
    from_date = request.POST.get('text4')
    to_date = request.POST.get('text5')
    reason = request.POST.get('text6')
    
    leave_record = Leave(
        employee_name=employee_name,
        employee_id=employee_id,
        leave_type=leave_type,
        from_date=from_date,
        to_date=to_date,
        reason=reason
    )
    leave_record.save()
    return redirect('dashboard')


def dashboard(request):
    return render(request, 'user.html')


def showleave(request):
    records = Leave.objects.all()
    records_mapped = {'Userrecords': records}
    return render(request, 'showleave.html', records_mapped)


def searchleave(request):
    return render(request, 'searchleave.html')


def searchleaveprocess(request):
    employee_id = request.POST.get('text1')
    employee_name = request.POST.get('text2')

    user = Leave.objects.all()
    if employee_id:
        user = user.filter(employee_id=employee_id)
    if employee_name:
        user = user.filter(employee_name__icontains=employee_name)

    return render(
        request,
        'searchleave.html',
        {
            'Userrecords': user,
            'searched': True,
        }
    )
def modifyleave(request):
    return render(request, 'modifyleave.html')
def modifyleaveprocess(request):
    employee_name = request.POST.get('text1')
    employee_id = request.POST.get('text2')
    leave_type = request.POST.get('text3')
    from_date = request.POST.get('text4')
    to_date = request.POST.get('text5')
    reason = request.POST.get('text6')
    
    Leave.objects.filter(employee_id=employee_id).update(
        employee_name=employee_name,
        leave_type=leave_type,
        from_date=from_date,
        to_date=to_date,
        reason=reason
    )
    return redirect('showleave')

def deleterecords(request):
    return render(request, 'deleterecords.html')

def deleterecordprocess(request):
    employee_id = request.POST.get('text1')
    user1 = Leave.objects.filter(employee_id=employee_id)
    user1.delete()
    return redirect('showleave')


def logout_user(request):
    request.session.flush()
    return redirect('homepage')

def manager_login(request):
    return render(request, 'managerlogin.html')

def managerloginprocess(request):
    Username = request.POST.get('text1')
    Password = request.POST.get('text2')
    if Username == 'manager' and Password == 'manager123':
        return redirect('/manager_login/dashboard/')
    return HttpResponse('Invalid username or password.')


def manager_dashboard(request):
     return render(request, 'manageradminlogin.html')


def pendingleaves(request):
    pending_leaves = Leave.objects.filter(status='Pending')
    pending_leaves_mapped={'pending_leaves': pending_leaves}
    return render(request, 'pendingleaves.html', pending_leaves_mapped)

def approveleave(request, leave_id):
    leave_record = Leave.objects.get(id=leave_id)
    leave_record.status = "Approved"
    leave_record.save()
    return redirect('pendingleaves')


def rejectleave(request, leave_id):
    leave_record = Leave.objects.get(id=leave_id)
    leave_record.status = "Rejected"
    leave_record.save()
    return redirect('pendingleaves')


def approvedleaves(request):
    leaves = Leave.objects.filter(status='Approved')
    context = {'leaves': leaves}
    return render(request, 'approvedleave.html', context)


def rejectedleaves(request):
    leaves = Leave.objects.filter(status='Rejected')
    context = {'leaves': leaves}
    return render(request, 'rejectedleave.html', context)

def manageradminlogin(request):
    return render(request, 'manageradminlogin.html')
