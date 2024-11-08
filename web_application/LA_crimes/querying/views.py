from django.db.models import F
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.db import connection
from django import forms

from .models import Area, Weapon

class QueryForm(forms.Form):
	query_choices = [(key, f"Query {key}") for key in range(1, 13 + 1)]
	query_id = forms.ChoiceField(choices=query_choices, label="Select Query")
	
	param1 = forms.CharField(required=False, label="Parameter 1")
	param2 = forms.CharField(required=False, label="Parameter 2")
	param3 = forms.CharField(required=False, label="Parameter 3")

	def get_params(self):
		params = []
		for i in range(1, 3 + 1):
			params.append(self.cleaned_data.get(f'param{i}'))

		return params


def execute_query(query_id, params):
	if query_id == 1:
		results = Area.objects.all()
	else:
		results = Weapon.objects.all()

	return results

def query_view(request):
	results = None
	query_id = None

	if request.method == 'POST':
		form = QueryForm(request.POST)
		
		if form.is_valid():
			query_id = form.cleaned_data['query_id']
	
			params = form.get_params()  
			results = execute_query(int(query_id), params) 
		return render(request, 'querying/query_result.html', {'form': form, 'query_id': query_id, 'results': results})

	else:
		form = QueryForm()
		return render(request, 'querying/query.html', {'form': form, 'query_id': query_id, 'results': results})

	print("query_id: ", query_id)
	print('results', results)

	return render(request, 'querying/query.html', {'form': form, 'query_id': query_id, 'results': results})
