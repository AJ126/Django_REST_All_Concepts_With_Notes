# Accessing POST Request Data in Django and DRF

## 9. Access POST Request Data in Django

When a partner application sends data to our API using the POST method, we need to access the data inside the `post()` method.

In normal Django views, we can access the raw request body using:

```python
request.body
```

The `request.body` property returns the raw request body as bytes.

If the incoming data is JSON, we need to decode it and convert it into a Python object.

### Example using normal Django

```python
import json

from django.http import JsonResponse
from django.views import View

class CustomerCreateView(View):

    def post(self, request, *args, **kwargs):

        try:
            data = json.loads(request.body.decode('utf-8'))

        except (json.JSONDecodeError, UnicodeDecodeError):

            return JsonResponse(
                {'error': 'Invalid JSON data'},
                status=400
            )

        # Access the received data
        name = data.get('name')
        address = data.get('address')

        return JsonResponse({
            'message': 'Data received successfully',
            'name': name,
            'address': address
        })
```

**Explanation:**

1. `request.body` gets the raw request body in bytes.
2. `.decode('utf-8')` converts the bytes into a string.
3. `json.loads()` converts the JSON string into a Python dictionary.
4. We can access individual values using `data.get()`.
5. `json.JSONDecodeError` handles invalid JSON data.
6. `UnicodeDecodeError` handles data that cannot be decoded as UTF-8.

### Important: request.body vs request.data

In normal Django views, we commonly use `request.body` to access raw request data.

In Django REST Framework, we generally use:

```python
request.data
```

DRF automatically parses incoming request data based on the request's content type and configured parsers.

**Example using DRF:**

```python
from rest_framework.views import APIView
from rest_framework.response import Response

class CustomerCreateAPIView(APIView):

    def post(self, request, *args, **kwargs):

        data = request.data

        name = data.get('name')
        address = data.get('address')

        return Response({
            'message': 'Data received successfully',
            'name': name,
            'address': address
        })
```

**Remember:**

| Normal Django | Django REST Framework |
|---|---|
| `request.body` | `request.data` |
| Raw request body in bytes | Parsed request data |
| We may need to decode and parse JSON manually | DRF parses supported request formats automatically |
