from django.shortcuts import render, redirect
from .models import Area, Weapon
from .forms import QueryForm, ReportForm


def execute_query(query_id, params):
	print("query_id", query_id)
	if query_id == 1:
		results = Area.objects.all()
	else:
		results = Weapon.objects.all()

	return results

def get_result_html(query_id):
	if query_id == 1:
		html = 'querying/query_results.html'
	else:
		html = 'querying/query_results.html'

	return html

def query_view(request):
	results = None
	query_id = None

	if request.method == 'POST':
		form = QueryForm(request.POST)
		
		if form.is_valid():
			query_id = int(form.cleaned_data['query_id'])
	
			params = form.get_params()  
			results = execute_query(query_id, params) 

		html_file = get_result_html(query_id) 
	else:
		form = QueryForm()
		html_file = 'querying/query_form.html'


	return render(request, html_file, {'form': form, 'query_id': query_id, 'results': results})


def insert_report_view(request):
	message = None
	if request.method == 'POST':
		form = ReportForm(request.POST)
		if form.is_valid():
			# form.save()
			message = "Insert of report with dr_no %s was successful!" % form.cleaned_data['dr_no']
			print(form.as_p)
	else:
		form = ReportForm()

	return render(request, 'querying/insert_form.html', {'form': form, 'message': message})


def main_view(request):
    return render(request, 'querying/index.html')