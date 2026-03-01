from django import forms
from django .contrib.auth.models import Usercreationform
from django.contrib.auth.models import User
from .models import topic, post

class NewTopicForm(forms.ModelForm):
    message = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 6}),
        max_length=4000,
        help_text="max 4000 characters"
    )
    class Meta:
        model = topic
        fields = ['subject', 'message']
class PostForm(forms.ModelForm):
    class meta:
        model = post
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 6}),
        }
        class signupform(UserCreationForm):
            email = forms.EmailField(max_length=200, help_text="Required")
            class Meta:
                model=User
                fields=['username', 'email', 'password1', 'password2']
                class profileform(forms.ModelForm):
                    class Meta:
                        model = User
                        fields = ["first_name", "last_name", "email"]