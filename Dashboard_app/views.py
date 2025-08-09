from django.shortcuts import render,get_object_or_404
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from django.contrib.auth.models import User
from . models import Employee,Leave
from django.contrib.auth import authenticate


# Create your views here.
@api_view(['POST'])
def register(request):
    username=request.data.get('username')
    password=request.data.get('password')
    designation=request.data.get('designation')
    if not username or not password or not designation:
        return Response({'error': 'Username, password, and designation are required'}, status=status.HTTP_400_BAD_REQUEST)
    if designation not in ['Employee', 'Admin','SuperAdmin']:
        return Response({'error': 'Invalid designation'}, status=status.HTTP_400_BAD_REQUEST)

    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)

    user=User.objects.create_user(username=username,password=password)
    Employee.objects.create(user=user,is_approved=False,designation=designation)
    return Response({'message':'Registration SuccessFully Done'},status=status.HTTP_201_CREATED)

@api_view(['POST'])
def login_view(request):
    username=request.data.get('username')
    password=request.data.get('password')

    user=authenticate(username=username,password=password)
    if user:
        emplo=Employee.objects.filter(user=user).exists()
        return Response({
            'message':'Login SuccessFull',
            'username':user.username,
            'designation':emplo.designation if emplo else 'Not A valid Designation',
            'is_superuser':user.is_superuser,
        },status=status.HTTP_200_OK)
    else:
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
    
@api_view(['POST'])
def profile(request):
    employee=get_object_or_404(Employee,user=request.user)
    image=request.data.get('image')
    if not image:
        return Response({'message':'Image is required'}, status=status.HTTP_400_BAD_REQUEST)
    employee.image=image
    employee.save()
    return Response({'message': 'Image Added Successfully'}, status=status.HTTP_200_OK)
    

@api_view(['POST'])
def apply_leave(request):
    requested_by=request.data.get('requested_by')
    reason = request.data.get('reason')
    from_date = request.data.get('from_date')
    to_date = request.data.get('to_date')
    if not requested_by or not reason or not from_date or not to_date:
        return Response(
            {'error': 'requested_by, reason, from_date, and to_date are required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    Leave.objects.create(
        requested_by=requested_by,
        reason=reason,
        from_date=from_date,
        to_date=to_date,
        is_approved=False,
        status='Pending'
        )
    return Response({'message': 'Leave request submitted'}, status=status.HTTP_201_CREATED)

@api_view(['GET'])
def admin_dashboard(request):
    if not request.user.is_superuser:
        return Response({'error':'This is for SuperUsers Only'},status=status.HTTP_400_BAD_REQUEST)
    pending_employee_approval=Employee.objects.filter(is_approved=False).count()
    pending_leave_approval=Leave.objects.filter(is_approved=False).count()
    return Response({
        'message':f"Welcome Back, {request.user.username}",
        'designation':'SuperAdmin',
        'pending_employee_approval':pending_employee_approval,
        'pending_leave_approval':pending_leave_approval
    },status=status.HTTP_200_OK)

