from django.shortcuts import render
from googletrans import Translator

# Create your views here.
def home(request):

    if request.method == 'POST' :
        text = request.POST['text']
        dest =request.POST['dest']

        translator = Translator()
        translation = translator.translate(text, dest=dest)

        context = {'textToBeTranslated':'textToBeTranslated'}
        return render(request, 'translatorApp/home.html', context)

