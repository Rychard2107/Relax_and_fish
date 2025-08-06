from django.shortcuts import render, redirect
from django.views import View
from .forms import FisherForm

class FisherCreateView(View):
    template_name = 'fisheringApp/pages/registerFisher.html'
    form_class = FisherForm

    def get(self, request):
        form = self.form_class()
        return render(request, self.template_name, {'form': form})
    
    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            form.save()
            return redirect('fisheringApp:beach')
        return render(request, self.template_name, {'form': form, 'errors': form.errors})

class BeachView(View):
    template_name = 'fisheringApp/pages/beach.html'

    def get(self, request):
        return render(request, self.template_name)