from django.forms import forms
from tweets.models import *
from tweets import *
import os, random
from django import forms
def get_filename_ext(filepath):
    base_name = os.path.basename(filepath)
    name, ext = os.path.splitext(base_name)
    return name, ext

def upload_image_path(instance, filename):
    new_filename = random.randint(1, 1000000)
    name, ext = get_filename_ext(filename)
    final_filename = "{new_filename}{ext}".format (new_filename=new_filename, ext=ext)
    return 'products/{new_filename}/{final_filename}'.format(new_filename=new_filename, final_filename=final_filename)

class TweetForm(forms.Form):
    content = models.TextField()
    image = forms.ImageField(required=False,widget=forms.ClearableFileInput(attrs={'class': 'form-control'}))

def clean_content(self):
    content = self.cleaned_data.get('content')
    if 'Bobo' in content:
        raise forms.ValidationError('The word Bobo is not allowed in content'),
    if 'Fuck' in content:
        raise forms.ValidationError('The word Fuck is not allowed in content'),
    if 'Shit' in content:
        raise forms.ValidationError('The word Shit is not allowed in content'),
    return content

