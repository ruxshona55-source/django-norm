from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django import forms

class RegisterForm(forms.ModelForm):
    re_password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'password','re_password')
        widgets = {
            'password': forms.PasswordInput(),
        }
    def clean(self):
        password=self.cleaned_data.get('password')
        re_password=self.cleaned_data.get('re_password')
        if password != re_password:
            raise forms.ValidationError("Passwords don't match")
        self.cleaned_data['re_password'] = password
        return self.cleaned_data


    def save(self, commit=True):
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            first_name=self.cleaned_data['first_name'],
            last_name=self.cleaned_data['last_name'],
            password=self.cleaned_data['password']
        )
        return user
    # def save(self,commit=True):
    #
    #     user=User.objects.create_user(
    #         **self.cleaned_data
    #     )
    #     return user
class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        password = cleaned_data.get('password')
        user = authenticate(username=username, password=password)
        if not user:
            raise forms.ValidationError("Invalid username and/or password.")

        cleaned_data['user'] = user
        return cleaned_data
# class LoginForm(forms.Form):
#     username=forms.CharField()
#     password=forms.CharField(widget=forms.PasswordInput)
#     def clean(self):
#         username = self.cleaned_data.get('username')
#         password = self.cleaned_data.get('password')
#         user = authenticate(username=username, password=password)
#         if not user:
#             raise forms.ValidationError("Invalid username and/or password.")
#         return {'user:':user}