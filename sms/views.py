from django.shortcuts import render,HttpResponse
from django.core.mail import send_mail
from django.conf import settings
from .forms import SmsForm
from .utils import generate_otp_code
code=generate_otp_code()

def send_sms(request):
        form = SmsForm(request.POST)
        if request.method == 'POST':
            if form.is_valid():
                send_mail(
                    subject=form.cleaned_data['subject'],
                    message=code,
                    from_email=settings.EMAIL_HOST_USER,
                    recipient_list=[form.cleaned_data['mail_to']]
                )
                return HttpResponse(f'Email sent!{form.cleaned_data["mail_to"]}')
        else:
            form = SmsForm()
        context = {
            'form': form,
        }
        return render(request, 'send_sms.html', context)