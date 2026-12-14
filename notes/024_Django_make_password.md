make_password()
	- make_password() is a Django function used to convert a plain-text password into a securely hashed password before saving it in the database.
	- Why we used it ?
		Suppose a user sends this POST request:
			{"name": "Shiv", "password": "shiv123", "is_active": true}
		If you directly save this password:
			in database store in string format
			The password is stored as plain text. Anyone who gets access to the database can read the original password.
	- so that why django provide make_password() to store password in hash format
	- how to use it
		from django.contrib.auth.hashers import make_password
		
		def create(self, validated_data):
		# Hash the password
		validated_data['password'] = make_password(validated_data['password'])
		# Save the record
		return fields_form_serializer_option_show.objects.create(**validated_data)
		
	- i implemented create method in serializer so i used it in serializer
