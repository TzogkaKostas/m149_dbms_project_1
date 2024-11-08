from django.db import models
from django.core.validators import MinLengthValidator


class Area(models.Model):
	id = models.IntegerField(primary_key=True)
	name = models.CharField(max_length=255)

	class Meta:
		db_table = '"area"'

	def __str__(self):
		return f"(id={self.id}, name='{self.name}')"

class Premise(models.Model):
	id = models.IntegerField(primary_key=True)
	description = models.CharField(max_length=255)

	class Meta:
		db_table = '"premise"'

	def __str__(self):
		return f"(id={self.id}, description='{self.description}')"

class Weapon(models.Model):
	id = models.IntegerField(primary_key=True)
	description = models.CharField(max_length=255)

	class Meta:
		db_table = '"weapon"'

	def __str__(self):
		return f"(id={self.id}, description='{self.description}')"

class Status(models.Model):
	id = models.CharField(max_length=2, 
						  validators=[MinLengthValidator(2)], primary_key=True)
	description = models.CharField(max_length=255)

	class Meta:
		db_table = '"status"'

	def __str__(self):
		return f"(id='{self.id}', description='{self.description}')"


class Area(models.Model):
	id = models.IntegerField(primary_key=True)
	name = models.CharField(max_length=255)

	class Meta:
		db_table = '"area"'

	def __str__(self):
		return f"(id={self.id}, name='{self.name}')"
	

class Report(models.Model):
	dr_no = models.CharField(max_length=9, primary_key=True)
	date_rptd = models.DateTimeField(null=True, blank=True)
	date_occ = models.DateTimeField(null=True, blank=True)
	time_occ = models.TimeField(null=True, blank=True)
	victim_age = models.SmallIntegerField(null=True, blank=True)
	victim_sex = models.CharField(max_length=1, null=True, blank=True)
	victim_descent = models.CharField(max_length=1, null=True, blank=True)
	location = models.CharField(max_length=255, null=True, blank=True)
	cross_street = models.CharField(max_length=255, null=True, blank=True)
	latitude = models.FloatField(null=True, blank=True)
	longitude = models.FloatField(null=True, blank=True)

	class Meta:
		db_table = 'report'

	def __str__(self):
		return (f"Report {self.dr_no} | Date Reported: {self.date_rptd} | Date Occurred: {self.date_occ} | "
				f"Time Occurred: {self.time_occ} | Victim Age: {self.victim_age} | Victim Sex: {self.victim_sex} | "
				f"Victim Descent: {self.victim_descent} | Location: {self.location} | Cross Street: {self.cross_street} | "
				f"Latitude: {self.latitude} | Longitude: {self.longitude}")