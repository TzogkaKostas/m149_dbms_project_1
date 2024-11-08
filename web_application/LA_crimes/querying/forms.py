from django import forms

from .models import Report

class QueryForm(forms.Form):
	query_choices = [(key, f"Query {key}") for key in range(1, 13 + 1)]
	query_choices = [(0, "Query by area")] + query_choices
	print(query_choices)
	query_id = forms.ChoiceField(choices=query_choices, label="Select Query")
	
	param1 = forms.CharField(required=False, label="Parameter 1")
	param2 = forms.CharField(required=False, label="Parameter 2")
	param3 = forms.CharField(required=False, label="Parameter 3")

	def get_params(self):
		params = []
		for i in range(1, 3 + 1):
			params.append(self.cleaned_data.get(f'param{i}'))

		return params
	

class ReportForm(forms.ModelForm):
	class Meta:
		model = Report
		fields = [
			'dr_no', 'date_rptd', 'date_occ', 'time_occ', 'victim_age',
			'victim_sex', 'victim_descent', 'location', 'cross_street', 
			'latitude', 'longitude'
		]
		widgets = {
			'date_rptd': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
			'date_occ': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
			'time_occ': forms.TimeInput(attrs={'type': 'time'}),
		}
		
	def get_params(self):
		params = []
		for i in range(1, 3 + 1):
			params.append(self.cleaned_data.get(f'param{i}'))

		return params