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
	

class ReportForm(forms.Form):
	DR_NO = forms.CharField(max_length=9)
	Date_Rptd = forms.DateTimeField(required=False)
	DATE_OCC = forms.DateTimeField(required=False)
	TIME_OCC = forms.TimeField(required=False)
	AREA = forms.CharField(max_length=255, required=False)
	AREA_NAME = forms.CharField(max_length=255, required=False)
	Rpt_Dist_No = forms.CharField(max_length=255, required=False)
	Part_1_2 = forms.CharField(max_length=1, required=False)
	Crm_Cd = forms.CharField(max_length=255, required=False)
	Crm_Cd_Desc = forms.CharField(max_length=255, required=False)
	Mocodes = forms.CharField(max_length=255, required=False)
	Vict_Age = forms.IntegerField(required=False)
	Vict_Sex = forms.CharField(max_length=1, required=False)
	Vict_Descent = forms.CharField(max_length=1, required=False)
	Premis_Cd = forms.CharField(max_length=255, required=False)
	Premis_Desc = forms.CharField(max_length=255, required=False)
	Weapon_Used_Cd = forms.CharField(max_length=255, required=False)
	Weapon_Desc = forms.CharField(max_length=255, required=False)
	Status = forms.CharField(max_length=255, required=False)
	Status_Desc = forms.CharField(max_length=255, required=False)
	Crm_Cd_1 = forms.CharField(max_length=255, required=False)
	Crm_Cd_2 = forms.CharField(max_length=255, required=False)
	Crm_Cd_3 = forms.CharField(max_length=255, required=False)
	Crm_Cd_4 = forms.CharField(max_length=255, required=False)
	LOCATION = forms.CharField(max_length=255, required=False)
	Cross_Street = forms.CharField(max_length=255, required=False)
	LAT = forms.FloatField(required=False)
	LON = forms.FloatField(required=False)

	# Widgets for date and time fields
	widgets = {
		'Date_Rptd': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
		'DATE_OCC': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
		'TIME_OCC': forms.TimeInput(attrs={'type': 'time'}),
	}
		
	def get_params(self):
		params = []
		for i in range(1, 11 + 1):
			params.append(self.cleaned_data.get(f'param{i}'))

		return params