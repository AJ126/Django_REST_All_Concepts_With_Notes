Model Dropdown options
	
	
Modern approach: TextChoices
	Django also provides TextChoices and IntegerChoices for defining choices cleanly.
		
	TextChoices:
		
		class dataInfo(models.Model):
			class Status(models.TextChoices):
				ACTIVE = 'A', 'Active'
				INACTIVE = 'I', 'Inactive'
				PENDING = 'P', 'Pending'
			name = models.CharField(max_length=100)
			status = models.CharField(max_length=1,
				choices=Status.choices,
				default=Status.PENDING
			)
			
	IntegerChoices:
		class dataInfo(models.Model):
			class Department(models.IntegerChoices):
				HR = 1, 'Human Resources'
				IT = 2, 'Information Technology'
				SALES = 3, 'Sales'
			department = models.IntegerField(choices=Department.choices)
