from django import forms

class SmsForm(forms.Form):
    subject = forms.CharField(label='Subject', max_length=100)
    message = forms.CharField(label='Message', widget=forms.Textarea)
    mail_to = forms.CharField(label='EMAIL TO', max_length=100)