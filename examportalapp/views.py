from django.db import connection
from django.shortcuts import render
from django.contrib.auth import logout

from .models import Questions, UserData , Result




                            
def Home (request):
    return render(request ,'Student/home.html')

def Give_Me_Questioncurd_Page(request):
    return render(request,'Questions/questioncurd.html')

def Give_Me_AddQuestion_Page(request):
    return render(request,'Questions/addquestion.html')

def Give_Me_ViewQuestion_Page(request):
    return render(request,'Questions/viewquestion.html')

def Give_Me_UpdateQuestion_Page(request):
    return render(request,'Questions/updatequestion.html')

def Give_Me_DeleteQuestion_Page(request):
    return render(request,'Questions/deletequestion.html')

def Give_Me_ShowAllQuestion_Page(request):
    qdata = Questions.objects.all()
    return render(request,'Questions/showallquestion.html',{'qdata':qdata})




# def AddQuestions(request):
#   qno = request.GET['qno']
#   qtext =request.GET['qtext']
#   op1 =request.GET['op1']
#   op2 =request.GET['op2']
#   op3 =request.GET['op3']
#   op4 =request.GET['op4']
#   subject = request.GET['subject']
#   answer = request.GET['answer']

#   Questions.objects.create(qno = qno , qtext = qtext ,op1 = op1, op2 = op2, op3 = op3 , op4 = op4 , subject = subject, ans = answer)
#   return render (request,'Questions/addquestion.html' ,{'message' : 'Question add Successfully'})

def AddQuestions(request):
    if request.method == "POST":
        qno = request.POST.get('qno')
        qtext = request.POST.get('qtext')
        op1 = request.POST.get('op1')
        op2 = request.POST.get('op2')
        op3 = request.POST.get('op3')
        op4 = request.POST.get('op4')
        subject = request.POST.get('subject')
        answer = request.POST.get('answer')

        Questions.objects.create(
            qno=qno,
            qtext=qtext,
            op1=op1,
            op2=op2,
            op3=op3,
            op4=op4,
            subject=subject,
            ans=answer
        )

        return render(
            request,
            'Questions/addquestion.html',
            {'message': 'Question added successfully'}
        )

    return render(request, 'Questions/addquestion.html')

# def View_Question(request):
#     qno = request.GET['qno']
#     qdata = Questions.objects.get(qno=qno)
#     return render (request,'Questions/viewquestion.html' ,{'qdata' : qdata})
def View_Question(request):
    if request.method == "POST":
        qno = request.POST.get('qno')

        try:
            qdata = Questions.objects.get(qno=qno)

            return render(request, 'Questions/viewquestion.html', {
                'qdata': qdata
            })

        except Questions.DoesNotExist:
            return render(request, 'Questions/viewquestion.html', {
                'message': 'Question not found'
            })

    return render(request, 'Questions/viewquestion.html')

def View_Question_Update(request):
    qno = request.GET.get('qno') or request.POST.get('qno')

    if not qno:
        return render(request, 'Questions/updatequestion.html', {
            'message': 'Please enter Question Number'
        })

    qdata = Questions.objects.get(qno=qno)

    return render(request, 'Questions/updatequestion.html', {
        'qdata': qdata
    })

def UpdateQuestion(request):
    if request.method == "POST":
        qno = request.POST.get('qno')

        try:
            question = Questions.objects.get(qno=qno)

            question.qtext = request.POST.get('qtext')
            question.op1 = request.POST.get('op1')
            question.op2 = request.POST.get('op2')
            question.op3 = request.POST.get('op3')
            question.op4 = request.POST.get('op4')
            question.subject = request.POST.get('subject')
            question.ans = request.POST.get('answer')

            question.save()

            return render(request, 'Questions/updatequestion.html', {
                'message': 'Question updated successfully'
            })

        except Questions.DoesNotExist:
            return render(request, 'Questions/updatequestion.html', {
                'message': 'Question not found'
            })

    return render(request, 'Questions/updatequestion.html')
def View_Question_Delete(request):
    qno = request.GET['qno']
    qdata = Questions.objects.get(qno=qno)
    return render (request,'Questions/deletequestion.html' ,{'qdata' : qdata})


def DeleteQuestion(request):
    if request.method == "POST":
        qno = request.POST.get('qno')

        try:
            question = Questions.objects.get(qno=qno)
            question.delete()

            return render(request, 'Questions/deletequestion.html', {
                'message': 'Question deleted successfully'
            })

        except Questions.DoesNotExist:
            return render(request, 'Questions/deletequestion.html', {
                'message': 'Question not found'
            })

    return render(request, 'Questions/deletequestion.html')

                                 




def GiveMeRagisterPage(request):
    return render(request,'Student/ragister.html')



def Ragister(request):
    if request.method == "POST":
        uname = request.POST.get('username')
        passwd = request.POST.get('password')
        mobno = request.POST.get('mobno')

        if UserData.objects.filter(username=uname).exists():
            return render(request, 'Student/ragister.html', {
                'message': 'Username already exists! Please use another username.'
            })

        UserData.objects.create(
            username=uname,
            password=passwd,
            mobno=mobno
        )

        return render(request, 'Student/login.html', {
            'message': 'User registered successfully'
        })

    return render(request, 'Student/ragister.html')
def GiveMeLoginPage(request):
    return render(request,'Student/login.html')

def Give_Me_UpdateQuestion_Page(request):
    return render(request, 'Questions/updatequestion.html')



#     uname = request.GET['username']
#     passwd = request.GET['password']
#     udata = UserData.objects.get(username = uname)

#     if (udata.password == passwd):
#         request.session['username'] = uname
#         request.session['answer'] = {}
#         request.session['score'] = 0
#         request.session['qno'] = 0 
#         return render(request,'Questions/subject.html')
#     else :
#         return render(request,'Student/login.html',{'message':'invalid password'})
    
def GiveMeUserCurdPage(request):
    return render(request,'Student/usercurd.html')


def GiveMeShowAllPage(request):
    udata = UserData.objects.all()
    return render(request,'Student/showall.html',{'udata':udata})
 

def AddUser(request):
    uname = request.GET['username']
    passwd = request.GET['password']
    mobno = request.GET['mobno']

    UserData.objects.create(username = uname, password = passwd , mobno = mobno)
    return render(request,'Student/usercurd.html',{'message': 'user ragister successfully'})
def Login(request):
    if request.method == "POST":

        uname = request.POST.get('username')
        passwd = request.POST.get('password')

        try:
            udata = UserData.objects.get(username=uname)

            if udata.password == passwd:

                request.session['username'] = uname
                request.session['answer'] = {}
                request.session['score'] = 0
                request.session['qno'] = 0

                return render(request, 'Questions/subject.html')

            else:
                return render(request, 'Student/login.html', {
                    'message': 'Invalid password'
                })

        except UserData.DoesNotExist:

            return render(request, 'Student/login.html', {
                'message': 'Username does not exist'
            })

    return render(request, 'Student/login.html')
def ShowUser(request):
    try : 
        uname = request.GET['username']
        udata = UserData.objects.get(username = uname)
        return render(request,'Student/usercurd.html',{'udata':udata})
    except :
         return render(request,'Student/usercurd.html',{'message': 'user not Found'})

def UpdateUser(request):
    uname = request.GET['username']
    udata = UserData.objects.filter(username = uname)
    udata.update(password = request.GET['password'], mobno = request.GET['mobno'])
    print(connection.queries)
    return render(request,'Student/usercurd.html',{'message': 'user update successfully'})

def DeleteUser(request):
    uname = request.GET['username']
    UserData.objects.filter(username = uname).delete()
    return render(request,'Student/usercurd.html',{'message': 'user delete successfully'})

def DeleteUserForShowAllPage(request):
    uname = request.GET['username']
    UserData.objects.filter(username = uname).delete()
    udata = UserData.objects.all()
    return render(request,'Student/showall.html',{'udata':udata})



from django.shortcuts import render
from examportalapp.models import Questions, UserData, Result


def StartTest(request):
    subject = request.GET.get('subject') or request.POST.get('subject')

    
    if 'allquestions' not in request.session:
        questions = list(Questions.objects.filter(subject=subject).values())
        if not questions:
            return render(request, 'Student/starttest.html', {
                'message': f'No questions for {subject}'
            })

        request.session['allquestions'] = questions
        request.session['qno'] = 0
        request.session['answer'] = {}

    allquestions = request.session['allquestions']
    qno = request.session['qno']

    
    if request.method == "POST":
        selected = request.POST.get('option')

        if selected is not None:
            question_data = allquestions[qno]

            
            request.session['answer'][qno] = {
                'qno': question_data['qno'],
                'qtext': question_data['qtext'],
                'op1': question_data['op1'],
                'op2': question_data['op2'],
                'op3': question_data['op3'],
                'op4': question_data['op4'],
                'selected': selected,
                'correct': question_data['ans']
            }

        if 'next' in request.POST:
            qno += 1

        elif 'previous' in request.POST:
            qno -= 1

        elif 'submit' in request.POST:
            
            score = sum(
                1 for ans in request.session['answer'].values()
                if ans['selected'] == ans['correct']
            )

            uname = request.session['username']
            udb = UserData.objects.get(username=uname)

            Result.objects.create(
                username=udb,
                subject=subject,
                score=score
            )

            
            response = list(request.session['answer'].values())

            
            del request.session['allquestions']
            del request.session['qno']
            del request.session['answer']

            return render(
                request,
                'Result/score.html',
                {'response': response, 'finalscore': score}
            )

    
    qno = max(0, min(qno, len(allquestions) - 1))
    request.session['qno'] = qno

    current_question = allquestions[qno]

    return render(request, 'Student/starttest.html', {
        'question': current_question,
        'qno': qno + 1,
        'total': len(allquestions)
    })

def SHowallresult(request):
    rdb = Result.objects.all()
    return render (request,'Result/showallresult.html',{'rdb':rdb})

def LogoutUser(request):
    logout(request)
    return render(request,'Student/login.html')


from django.shortcuts import redirect
from django.contrib.auth import logout

def LogoutUser1(request):
    logout(request)
    return redirect('examportalapp:home') 

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .serializer import userdataserilizer
from .models import UserData   

@api_view(['GET'])
def Emp_info(request):
    return Response({"name": "Ritik", "Address": "pune"})


@api_view(['GET'])
def GetUserAPI(request, username):
    userdb = get_object_or_404(UserData, username=username)
    
    return Response({
        'username': userdb.username,
        'password': userdb.password,
        'mobile_no': userdb.mobno
    }, status=status.HTTP_200_OK)
