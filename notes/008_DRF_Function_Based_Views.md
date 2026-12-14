# DRF Function-Based Views (FBV)

# 004. DRF Function-Based Views (FBV)

## 1. What are they?

DRF Function-Based Views let you create REST API endpoints using normal Python functions.

The `@api_view` decorator adds DRF API behavior to a function.

## 2. Example

```python
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(["GET"])
def product_list(request):
    return Response({"message": "All products"})
```

## 3. Example with GET and POST

```python
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Product
from .serializers import ProductSerializer

@api_view(["GET", "POST"])
def product_list(request):
    if request.method == "GET":
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    serializer = ProductSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)
```

## 4. Why do we use it?

- To create APIs with simple function-based logic.
- It can be easier to read for a small endpoint.
- DRF provides API request/response handling through the decorator.

## 5. When should we use it?

Use it when the API is small and a function is the clearest way to organize the logic.

For larger or more reusable class-based API structures, consider `APIView` or the generic view family.

## 6. Important points

- `@api_view([...])` lists the HTTP methods allowed by the endpoint.
- Use DRF's `Response` for API responses.
- `request.data` contains parsed request-body data.
- This is a DRF view, not an ordinary Django FBV.

## 7. Memory tip

**DRF FBV = create an API using a Python function and `@api_view`.**

---

API_View
	API_View is a django reset decorators, using this decorators, we can create function based apis
	exampple:
		from django.shortcuts import render
		from rest_framework.decorators import api_view
		from rest_framework.response import Response
		from rest_framework import status
		from customers.models import *
		# Create your views here.
		@api_view(['GET'])
		def show_customer(request):
			qs = Customer.objects.all().values()
			return Response(list(qs), status=status.HTTP_200_OK)
			
	
	Why are we using .values()?
		You might wonder why we are not writing:
			customers = Customer.objects.all()
			return Response(customers)
		The reason is that Customer.objects.all() returns Django model objects inside a QuerySet.
		DRF's Response expects data that can be rendered into a supported format. Raw model instances are not directly JSON-serializable.
		For this introductory example, .values() gives us dictionary-like data that we can return.
		This is not the recommended approach for building complete DRF applications. proper solution is use serializer
		
	what happend if we are not use values() like: Customer.objects.all().values() instead of this if we use Customer.objects.all()
		if we use this "Customer.objects.all()" we get run time error like : TypeError: Object of type Customer is not JSON serializable
		
	why we use list into return response like :  list(qs) into return Response(list(qs), status=status.HTTP_200_OK) ?
		Convert QuerySet into a list
		This converts the QuerySet of dictionary-like records into a Python list.
