from django.db import models
from django.core.validators import MinLengthValidator


class Area(models.Model):
	id = models.IntegerField(primary_key=True)
	name = models.CharField(max_length=255)

	class Meta:
		db_table = '"area"'

	def __str__(self):
		return f"(id={self.id}, name2='{self.name}')"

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
