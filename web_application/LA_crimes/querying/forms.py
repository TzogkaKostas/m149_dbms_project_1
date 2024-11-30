from django import forms

from .models import Report

class QueryForm(forms.Form):
	query_choices = [(key, f"Query {key}") for key in range(1, 5 + 1)]
	query_choices += [(6, f"Query 6a"), (7, f"Query 6b")]
	query_choices += [(key, f"Query {key-1}") for key in range(8, 10 + 1)]
	query_choices += [(11, f"Query 10a"), (12, f"Query 10b")]
	query_choices += [(key, f"Query {key-2}") for key in range(13, 15 + 1)]
	query_choices += [(16, "Query by area")]

	query_id = forms.ChoiceField(choices=query_choices, label="Select Query")
	
	param1 = forms.CharField(required=False, label="Parameter 1")
	param2 = forms.CharField(required=False, label="Parameter 2")
	param3 = forms.CharField(required=False, label="Parameter 3")
	param4 = forms.CharField(required=False, label="Parameter 4")

	def get_params(self):
		params = []
		for i in range(1, 4 + 1):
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
		for i in range(1, 4 + 1):
			params.append(self.cleaned_data.get(f'param{i}'))

		return params