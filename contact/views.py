from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .forms import MessageForm
from .models import Message

def send_message(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': True,
                    'message': 'Сообщение успешно отправлено!'
                })
            messages.success(request, 'Сообщение успешно отправлено!')
            return redirect('message_success')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                errors = {}
                for field, error_list in form.errors.items():
                    errors[field] = [str(error) for error in error_list]
                return JsonResponse({
                    'success': False,
                    'errors': errors
                }, status=400)
    else:
        form = MessageForm()
    return render(request, 'messages/message_form.html', {'form': form})

def message_success(request):
    return render(request, 'messages/message_success.html')

def message_list(request):
    messages_list = Message.objects.all().order_by('-created_at')
    return render(request, 'messages/message_list.html', {'messages': messages_list})