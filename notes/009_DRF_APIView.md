# DRF APIView

# 005. DRF `APIView`

## 1. What is it?

`APIView` is DRF's basic class-based API view. It extends Django's `View` and adds REST API features such as DRF requests and responses, authentication, permissions, and content negotiation.

You define methods such as `get()`, `post()`, `put()`, `patch()`, and `delete()` yourself.

## 2. Example

```python
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Product
from .serializers import ProductSerializer

class ProductAPIView(APIView):
    def get(self, request):
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
```

Connect it to a URL with `.as_view()`:

```python
path("products/", ProductAPIView.as_view()),
```

## 3. Why do we use it?

- To organize API logic inside a class.
- To get DRF's API-specific request and response handling.
- To control the behavior of each HTTP method.
- To implement custom business logic that does not fit standard CRUD behavior.

## 4. When should we use it?

Use `APIView` when you need strong control over the API request flow or have custom logic.

Example: calculate a shopping cart total, apply discounts, and return a custom result.

## 5. Important points

- You write the HTTP method handlers yourself.
- `APIView` does not automatically provide `queryset` and `serializer_class` helper facilities like `GenericAPIView`.
- It does not automatically implement CRUD operations.
- `GenericAPIView` inherits from `APIView`.

## 6. Memory tip

**APIView = custom API handling; you write the HTTP methods yourself.**

---

# REST Framework Views in Django REST Framework (DRF)

## 1. What are REST Framework Views?

Django REST Framework provides two important classes to define business logic for API views:

1. **APIView**
2. **ViewSet**

Both are used to build REST APIs, but they work differently.

- APIView gives us more control over individual HTTP methods.
- ViewSet groups related API actions together, such as listing, creating, updating, and deleting records.

### Response Class

To send responses to the partner/client application, DRF provides the `Response` class.

It is similar to Django's `HttpResponse` class, but it is specifically designed for REST APIs.

The `Response` class works with DRF renderers to convert response data into the appropriate output format, usually JSON.

**Example:**

```python
from rest_framework.response import Response

def example(request):
    data = {
        'name': 'Shiv',
        'info': 'Har Har Mahadev'
    }

    return Response(data)
```

DRF normally renders this response as JSON when the client requests JSON.

### Why do we need Serializers in POST requests?

In a POST request, the partner/client application generally sends resource data in JSON format.

Our Django application needs to:

1. Receive the incoming request.
2. Parse JSON into Python native data types.
3. Pass the data to a serializer.
4. Validate the data.
5. Save the data into the database if valid.
6. Send a response to the client.

**Important:** DRF parses incoming JSON automatically when using supported parsers. We can access the parsed data through `request.data`.

The serializer is responsible for validation and converting the validated data into a suitable form for creating or updating model objects.

---

# 2. APIView

`APIView` is the most basic class provided by Django REST Framework to build REST APIs.

It is similar to Django's traditional `View` class.

### Important Features of APIView

1. APIView is a child class of Django's `View` class through DRF's class hierarchy.
2. It allows us to define standard HTTP methods as class methods, such as:
   - `get()`
   - `post()`
   - `put()`
   - `patch()`
   - `delete()`
3. We have to write the business logic for each HTTP method ourselves.
4. It provides complete control over the API logic.
5. We can understand the execution flow clearly.
6. We have to define URL mappings manually.
7. It supports DRF features such as authentication, permissions, throttling, parsing, and content negotiation.

### Where are APIViews Best Suitable?

APIView is suitable in the following situations:

- If we want complete control over the business logic.
- If we want a clear execution flow.
- If we are calling other APIs in the same request.
- If we want to work with multiple data sources simultaneously.
- If we want to perform complex operations.
- If different HTTP methods require significantly different business logic.

## 3. Basic APIView Example

Let's create a simple APIView that returns customer information.

```python
from rest_framework.views import APIView
from rest_framework.response import Response


class informationView(APIView):

    def get(self, request):

        data = {
            'name': 'Shiv',
            'info': 'Har Har Mahadev',
            'phone': '8888120866'
        }

        return Response(data)
```

### Explanation

**1. `APIView`**

We inherit from DRF's `APIView` class.

**2. `get()`**

This method handles incoming GET requests.

**3. `request`**

It contains information about the incoming request.

**4. `Response(data)`**

It sends the response data back to the client. DRF renders the response according to the accepted response format.

## 4. URL Mapping in APIView

Unlike ViewSets with routers, APIView URL mappings are generally defined manually.

**views.py**

```python
from rest_framework.views import APIView
from rest_framework.response import Response


class informationView(APIView):

    def get(self, request):

        return Response({
            'message': 'GET request successful'
        })
```

**urls.py**

```python
from django.urls import path
from .views import informationView


urlpatterns = [
    path('information/', informationView.as_view()),
]
```

### Important Point: `as_view()`

In APIView, we use `as_view()` to convert the class-based view into a callable view function that Django can use in URL configuration.

Example:

```python
path('information/', informationView.as_view())
```

## 5. Handling Different HTTP Methods in APIView

APIView allows us to define separate methods for different HTTP requests.

| HTTP Method | Purpose | APIView Method |
|---|---|---|
| GET | Retrieve records | `get()` |
| POST | Create a new record | `post()` |
| PUT | Update an existing record | `put()` |
| PATCH | Partially update a record | `patch()` |
| DELETE | Delete a record | `delete()` |

### Example: APIView with Multiple HTTP Methods

```python
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class informationView(APIView):

    def get(self, request):

        return Response({
            'message': 'GET request successful'
        })

    def post(self, request):

        return Response({
            'message': 'POST request successful',
            'data': request.data
        }, status=status.HTTP_201_CREATED)

    def put(self, request):

        return Response({
            'message': 'PUT request successful',
            'data': request.data
        })

    def patch(self, request):

        return Response({
            'message': 'PATCH request successful',
            'data': request.data
        })

    def delete(self, request):

        return Response({
            'message': 'DELETE request successful'
        })
```

**Note:** This is a demonstration of HTTP method handling. It does not actually create, update, or delete database records. For real CRUD operations, we must write the corresponding database and serializer logic.

## 6. Accessing Request Parameters in APIView

In Django REST Framework's APIView, `request` is a DRF `Request` object.

DRF provides different ways to access incoming request data.

### 6.1 Query Parameters

If we want to get query parameters from the URL, we should use:

```python
id = request.query_params.get('id', None)
```

**Example URL:**

```text
http://127.0.0.1:8000/information/?id=1
```

**Example APIView:**

```python
from rest_framework.views import APIView
from rest_framework.response import Response


class informationView(APIView):

    def get(self, request):

        id = request.query_params.get('id', None)

        return Response({
            'id': id
        })
```

**Explanation:**

- `request.query_params` provides access to query parameters.
- `.get('id')` retrieves the value of the `id` parameter.
- `None` is returned if the parameter does not exist.

**Important:** `request.query_params` is DRF's recommended alternative to Django's `request.GET`.

### 6.2 Accessing URL Path Parameters

If we pass an ID directly in the URL path, we can access it through `kwargs` or as a method argument.

**urls.py**

```python
urlpatterns = [
    path('information/<int:id>/', informationView.as_view()),
]
```

**views.py**

```python
class informationView(APIView):

    def get(self, request, id):

        return Response({
            'id': id
        })
```

**Example URL:**

```text
http://127.0.0.1:8000/information/1/
```

### 6.3 Accessing POST Request Data

For POST, PUT, and PATCH requests, we generally use:

```python
request.data
```

**Example:**

```python
class informationView(APIView):

    def post(self, request):

        data = request.data

        return Response(data)
```

**Explanation:**

- `request.data` contains the parsed incoming request data.
- It can handle supported input formats such as JSON and form data.
- We normally pass this data to a serializer for validation.

### 6.4 Accessing Request Information: Quick Comparison

| Request Property | Purpose |
|---|---|
| `request.query_params` | Access query string parameters |
| `request.data` | Access parsed request body data |
| `request.user` | Access the authenticated user |
| `request.method` | Get the HTTP method |
| `request.FILES` | Access uploaded files |

## 7. APIView with Serializer

In real applications, we generally use serializers with APIView to validate incoming data and perform database operations.

### Example: Creating a Record

**serializers.py**

```python
from rest_framework import serializers
from app_003_serialization.models import information


class informationSerializer(serializers.ModelSerializer):

    class Meta:
        model = information
        fields = '__all__'
```

**views.py**

```python
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import informationSerializer


class informationView(APIView):

    def post(self, request):

        serializer = informationSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
```

### Explanation

1. The client sends a POST request containing JSON data.
2. `request.data` retrieves the parsed data.
3. `informationSerializer(data=request.data)` passes the data to the serializer.
4. `serializer.is_valid()` checks the incoming data.
5. `serializer.save()` creates a new database record.
6. `serializer.data` returns the serialized response.
7. If validation fails, `serializer.errors` returns the errors.

## 8. Important APIView Classes and Imports

| Class | Purpose |
|---|---|
| `APIView` | Base class for building DRF API views |
| `Response` | Returns API response data |
| `status` | Provides named HTTP status codes |
| `Request` | DRF request object |
| `JSONRenderer` | Renders response data as JSON |
| `JSONParser` | Parses incoming JSON request data |

Common imports:

```python
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework import serializers
```

---

# 9. ViewSet – Introduction

DRF also provides ViewSet classes to simplify API development.

A ViewSet groups related API actions into a single class instead of requiring us to write separate `get()`, `post()`, `put()`, and `delete()` methods.

Common ViewSet actions include:

| ViewSet Action | Purpose |
|---|---|
| `list()` | Retrieve all records |
| `retrieve()` | Retrieve a single record |
| `create()` | Create a new record |
| `update()` | Update an existing record |
| `partial_update()` | Partially update a record |
| `destroy()` | Delete a record |

Unlike APIView, ViewSets generally use action methods instead of directly defining HTTP method handlers.

ViewSets are commonly connected to URLs using DRF routers, which automatically generate URL patterns.

**Note:** ViewSets are covered in detail in a separate topic.

## 10. Difference Between APIView and ViewSet

| APIView | ViewSet |
|---|---|
| Uses HTTP method handlers such as `get()` and `post()`. | Uses actions such as `list()` and `create()`. |
| URL mappings are generally defined manually. | Routers can automatically generate URL mappings. |
| Gives direct control over each HTTP method. | Groups related API operations together. |
| Useful for complex or custom API logic. | Useful for standard CRUD-style APIs. |
| Requires us to write more request-handling code. | Can reduce repetitive code, especially with generic ViewSets and ModelViewSets. |

## 11. Final Summary

- DRF provides APIView and ViewSet to build REST APIs.
- APIView is similar to Django's traditional class-based View.
- APIView supports HTTP methods such as GET, POST, PUT, PATCH, and DELETE.
- We define separate methods for each HTTP method.
- URL mappings for APIView are generally created manually using `as_view()`.
- `Response` sends response data to the client and works with DRF renderers.
- `request.query_params` is used to access query parameters.
- `request.data` is used to access parsed request body data.
- Serializers validate incoming data and help create or update database objects.
- ViewSets group related API actions and can use routers for URL configuration.

**Remember this simple concept:**

```text
APIView
   |
   |-- get()
   |-- post()
   |-- put()
   |-- patch()
   |-- delete()


ViewSet
   |
   |-- list()
   |-- retrieve()
   |-- create()
   |-- update()
   |-- partial_update()
   |-- destroy()
```
