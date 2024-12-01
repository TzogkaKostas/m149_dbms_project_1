from django.shortcuts import render
from .forms import QueryForm, ReportForm
from .queries import execute_query, insert_data

g_insertion = False


def get_result_html(query_id):
	if query_id == 1:
		html = 'querying/query_results.html'
	else:
		html = 'querying/query_results.html'

	return html

def query_view(request):
	results = None
	columns = None
	query = None
	query_id = None
	query_name = None
	sql_params = None

	if request.method == 'POST':
		form = QueryForm(request.POST)
		
		if form.is_valid():
			query_id = int(form.cleaned_data['query_id'])
			query_name = form.fields['query_id'].choices[query_id-1][1]
	
			params = form.get_params()  
			results, columns, query, sql_params = execute_query(query_id, params) 

		html_file = get_result_html(query_id) 
	else:
		form = QueryForm()
		html_file = 'querying/query_form.html'

	return render(request, html_file, {'form': form, 'query_name': query_name, 
									'results': results, 'columns' : columns, 
									'query': query, 'sql_params' : sql_params})


def insert_report_view(request):
	message = None
	if request.method == 'POST':
		form = ReportForm(request.POST)
		if form.is_valid():
			insertion_status = insert_data(form.cleaned_data)

			if insertion_status:
				message = "Insert of report with DR_NO %s was successful!" % form.cleaned_data['DR_NO']
			else:
				message = "Insertion failed..."
	else:
		form = ReportForm()

	return render(request, 'querying/insert_form.html', {'form': form, 'message': message})


def main_view(request):
	return render(request, 'querying/index.html')