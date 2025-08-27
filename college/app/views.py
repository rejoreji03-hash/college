from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.models import User,auth
from .models import Teacher,Course,Student
from django.contrib.auth import login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# Create your views here.
def loginpage(request):
    return render(request,'loginpage.html')
def loginfun(request):
    if request.method=='POST':
        username=request.POST['usname']
        password=request.POST['pass']
        user=auth.authenticate(username=username,password=password)
        if user is not None:
            if user.is_staff:
                login(request,user)
                return redirect('adminhome')
            else:
                login(request,user)
                auth.login(request,user)
                return redirect('userhome')
        else:
            messages.info(request,'Invalid Username or Password')
            return redirect('loginpage')
def adddetails(request): 
    if request.method == 'POST':
        fname = request.POST['fname']
        lname = request.POST['lname']
        username = request.POST['username']
        age = request.POST['age']
        pwd = request.POST['pass']
        cpwd = request.POST['cpass']
        ph = request.POST['phone']
        image = request.FILES['image']
        address = request.POST['address']
        email = request.POST['email']
        course = request.POST.get('course')
        crs = Course.objects.get(id=course)

        # All checks in if-elif format
        if pwd != cpwd:
            messages.info(request, 'Passwords do not match')
            return redirect('teacherform')
        elif User.objects.filter(username=username).exists():
            messages.info(request, 'Username already exists')
            return redirect('teacherform')
        elif not ph.isdigit() or len(ph) != 10:
            messages.info(request, 'Invalid Phone Number')
            return redirect('teacherform')
        elif '@' not in email or '.com' not in email:
            messages.info(request, 'Enter a valid email address')
            return redirect('teacherform')
        elif User.objects.filter(email=email).exists():
            messages.info(request, 'Email already registered')
            return redirect('teacherform')
        else:
            # Save user if all checks passed
            user = User.objects.create_user(
                first_name=fname,
                last_name=lname,
                username=username,
                password=pwd,
                email=email
            )
            user.save()

            reg = Teacher(
                age=age,
                phone=ph,
                user=user,
                image=image,
                address=address,
                course=crs
            )
            reg.save()

            messages.info(request, 'Registration successful!')
            return redirect('loginpage')

def teacherform(request):
    tr=Course.objects.all()
    return render(request, 'teacherform.html',{'courses':tr})
from django.contrib import messages
from django.shortcuts import render
from .models import Teacher
@login_required(login_url='loginpage')
def userhome(request):
    teacher = None
    if request.user.is_authenticated:
        # Get teacher if exists, otherwise None
        teacher = Teacher.objects.filter(user=request.user).first()

        # Show welcome message only once per session
        if not request.session.get('welcome_shown', False):
            messages.success(request, f"Welcome {request.user.username}!")
            request.session['welcome_shown'] = True

    return render(request, 'userhome.html', {'teacher': teacher})
@login_required(login_url='loginpage')
def adminhome(request):
    return render(request, 'adminhome.html')
def navbar(request):
    return render(request,'navbar.html')
def coursepage(request):
    return render(request,'coursepage.html')
def add_course(request):
    if request.method=='POST':
        crsname=request.POST['crsname']
        crsfee=request.POST['crsfee']
        course=Course(coursename=crsname,fees=crsfee)
        course.save()
        messages.success(request,'Course Added Succesfully!!!')
        return redirect('coursepage')
@login_required(login_url='loginpage')
def Studentpage(request):
    std=Course.objects.all()
    return render(request,'studentpage.html',{'course':std})
def add_student(request):
    if request.method == 'POST':
        crname = request.POST['crsname']
        crs=Course.objects.get(id=crname)
        name = request.POST['stdname']
        age = request.POST['stdage']
        address = request.POST['stdaddress']
        dojoin = request.POST['stddojoin']
        student = Student(studentname=name,age=age,address=address,joiningdate=dojoin,course=crs)
        student.save()
        return redirect('studentdetails')
@login_required(login_url='loginpage')
def studentdetails(request):
    course=Student.objects.all()
    return render(request,'studentdetails.html',{'student':course})
def uptstudent(request,st):
    std=Student.objects.get(id=st)
    crs=Course.objects.all()
    return render(request,'uptstudent.html',{'student':std,'course':crs})
def edit_student(request,st):
    if request.method=='POST':
        student=Student.objects.get(id=st)
        student.studentname=request.POST.get('stdname')
        student.age=request.POST.get('stdage')
        student.address=request.POST.get('stdaddress')
        student.joiningdate=request.POST.get('stddojoin')
        crs=request.POST.get('crsname')
        std=Course.objects.get(id=crs)
        student.course=std
        student.save()
        return redirect('studentdetails')
def delstudent(request,st):
    std=Student.objects.get(id=st)
    std.delete()
    return redirect('studentdetails')
@login_required(login_url='loginpage')
def teacherdetails(request):
    tr=Teacher.objects.all()
    return render(request,'teacherdetails.html',{'teacher':tr})
def logoutfun(request):
    auth.logout(request)
    return redirect('loginpage')

@login_required(login_url='loginpage')
def edit_teacher(request, pk):
    teacher = get_object_or_404(Teacher, id=pk)
    user = teacher.user  # linked User object

    if request.method == 'POST':
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        username = request.POST.get('username')
        age = request.POST.get('age')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        email = request.POST.get('email')
        course_id = request.POST.get('course')
        image = request.FILES.get('image')

        # ✅ Validations
        if User.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, '⚠️ Username already exists')
            return redirect('edit_teacher', pk=teacher.id)

        elif not phone.isdigit() or len(phone) != 10:
            messages.error(request, '⚠️ Invalid Phone Number')
            return redirect('edit_teacher', pk=teacher.id)

        elif '@' not in email or '.com' not in email:
            messages.error(request, '⚠️ Enter a valid email address')
            return redirect('edit_teacher', pk=teacher.id)

        # ✅ Update User fields
        user.first_name = fname
        user.last_name = lname
        user.username = username
        user.email = email
        user.save()

        # ✅ Update Teacher fields
        teacher.age = age
        teacher.phone = phone
        teacher.address = address
        teacher.course = Course.objects.get(id=course_id)
        if image:
            teacher.image = image
        teacher.save()

        messages.success(request, '✅ Profile updated successfully!')
        return redirect('userhome')

    # GET request → Show form
    courses = Course.objects.all()
    return render(request, 'uptteacher.html', {
        'teacher': teacher,
        'courses': courses
    })

@login_required(login_url='loginpage')
def uptteacher(request):
    courses = Course.objects.all()
    teacher = Teacher.objects.get(user=request.user)
    return render(request, "uptteacher.html", {'teacher': teacher, 'courses': courses})

def viewteacher(request):
    tchr = Teacher.objects.get(user=request.user)
    return render(request, 'viewteacher.html', {'teacher': tchr})

def deleteteacher(request,tid):
    teacher = Teacher.objects.get(id=tid)
    usert = User.objects.get(id=teacher.user.id)
    teacher.delete()
    usert.delete()
    return redirect('teacherdetails')