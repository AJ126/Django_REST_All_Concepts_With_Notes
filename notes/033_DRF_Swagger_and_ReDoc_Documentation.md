# DRF – Swagger Documentation

## 1. What is Swagger?

Swagger is a tool used to generate interactive API documentation.

It helps frontend developers and backend developers understand and test available API endpoints.

Using Swagger, we can:

1. View all available API endpoints.
2. Understand HTTP methods such as GET, POST, PUT, PATCH and DELETE.
3. View request parameters and request body formats.
4. View API responses.
5. Execute API requests directly from the browser.
6. Understand API input and output structures.

### Real-life example

Suppose we have developed a Customer Management System with the following APIs:

```text
GET     /customers/
POST    /customers/
GET     /customers/1/
PUT     /customers/1/
PATCH   /customers/1/
DELETE  /customers/1/
```

Instead of explaining every endpoint manually, we can use Swagger to generate interactive documentation.

The frontend developer can open Swagger, understand the API structure and test the endpoints.

---

## 2. Install Swagger Package

We can use the `drf-yasg` package to generate Swagger and ReDoc documentation for Django REST Framework APIs.

Install the package using pip.

**Command:**

```bash
pip install drf-yasg
```

Alternatively:

```bash
python -m pip install drf-yasg
```

---

## 3. Configure settings.py

After installing the package, add `drf_yasg` and `rest_framework` to `INSTALLED_APPS`.

**settings.py**

```python
INSTALLED_APPS = [

    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Django REST Framework
    'rest_framework',

    # Swagger documentation
    'drf_yasg',
]
```

---

## 4. Configure Swagger in urls.py

Now we need to configure Swagger documentation URLs.

**urls.py**

```python
from django.contrib import admin
from django.urls import path

from rest_framework import permissions

from drf_yasg.views import get_schema_view
from drf_yasg import openapi


schema_view = get_schema_view(

    openapi.Info(

        title="My API Documentation",

        default_version='v1',

        description="Django REST Framework API Documentation",

    ),

    public=True,

    permission_classes=(permissions.AllowAny,),

)


urlpatterns = [

    path('admin/', admin.site.urls),

    # Swagger UI
    path(
        'swagger/',
        schema_view.with_ui('swagger', cache_timeout=0),
        name='swagger'
    ),

    # ReDoc UI
    path(
        'redoc/',
        schema_view.with_ui('redoc', cache_timeout=0),
        name='redoc'
    ),

]
```

### Explanation

**1. get_schema_view()**

```python
schema_view = get_schema_view(...)
```

This function creates the API schema view, which generates documentation based on the API information.

**2. openapi.Info()**

```python
openapi.Info(

    title="My API Documentation",

    default_version='v1',

    description="Django REST Framework API Documentation",

)
```

It defines basic API documentation information.

- `title`: API documentation title.
- `default_version`: API version.
- `description`: Description of the API.

**3. public=True**

```python
public=True
```

It allows the schema generator to include public API endpoints in the documentation.

**4. permission_classes**

```python
permission_classes=(permissions.AllowAny,)
```

It allows anyone to access the documentation view.

Remember that allowing access to Swagger documentation does not automatically make protected API endpoints publicly accessible. Those endpoints still follow their own authentication and permission settings.

**5. with_ui()**

```python
schema_view.with_ui('swagger', cache_timeout=0)
```

This displays the API documentation using Swagger UI.

```python
schema_view.with_ui('redoc', cache_timeout=0)
```

This displays the API documentation using ReDoc.

---

## 5. Run the Django Server

Start the Django development server.

```bash
python manage.py runserver
```

Now open the following URLs in your browser.

### Swagger documentation

```text
http://127.0.0.1:8000/swagger/
```

<badge color="success">Swagger UI</badge>

### ReDoc documentation

```text
http://127.0.0.1:8000/redoc/
```

<badge color="success">ReDoc UI</badge>

---

## 6. Swagger vs ReDoc

Both tools display API documentation, but their interfaces are different.

| Feature | Swagger UI | ReDoc |
|---|---|---|
| API documentation | Yes | Yes |
| Interactive API testing | Yes | Primarily documentation-focused |
| Request and response details | Yes | Yes |
| User interface | Interactive | Documentation-oriented |
| Best use | Testing APIs | Reading API documentation |

---

## 7. Adding Descriptions to API Endpoints

We can also add custom descriptions to individual API endpoints.

For example, `drf-yasg` provides the `swagger_auto_schema` decorator.

**views.py**

```python
from rest_framework import generics
from drf_yasg.utils import swagger_auto_schema

from .models import Customer
from .serializers import CustomerSerializer


class CustomerList(generics.ListCreateAPIView):

    queryset = Customer.objects.all()

    serializer_class = CustomerSerializer

    @swagger_auto_schema(
        operation_description="Retrieve all customer records."
    )
    def get(self, request, *args, **kwargs):

        return super().get(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Create a new customer record."
    )
    def post(self, request, *args, **kwargs):

        return super().post(request, *args, **kwargs)
```

Here:

- `swagger_auto_schema` customizes API documentation.
- `operation_description` provides a description of the API operation.
- The descriptions are displayed in Swagger documentation.

---

## 8. Important Points to Remember

1. Swagger is used to generate interactive API documentation.
2. `drf-yasg` is a package used to generate Swagger and ReDoc documentation.
3. Install it using `pip install drf-yasg`.
4. Add `drf_yasg` to `INSTALLED_APPS`.
5. Use `get_schema_view()` to configure the documentation.
6. Use `openapi.Info()` to provide API information.
7. Use `with_ui('swagger')` for Swagger UI.
8. Use `with_ui('redoc')` for ReDoc.
9. Use `swagger_auto_schema` to customize endpoint documentation.
10. Swagger documentation does not bypass the authentication and permissions configured on individual API endpoints.

**Note:** `drf-yasg` generates OpenAPI 2.0 (Swagger 2.0) documentation. For newer OpenAPI 3.x documentation, another commonly used package is `drf-spectacular`.

---

## 9. Practice Exercise

Create a Customer Management API using Django REST Framework.

Implement these endpoints:

```text
GET     /customers/
POST    /customers/
GET     /customers/1/
PUT     /customers/1/
PATCH   /customers/1/
DELETE  /customers/1/
```

Now configure Swagger and complete the following tasks:

1. Display all Customer API endpoints in Swagger.
2. Test the GET endpoint.
3. Create a customer using POST.
4. Update a customer using PUT and PATCH.
5. Delete a customer using DELETE.
6. Add descriptions to the API endpoints.

**Expected result:** You should be able to view and test your Customer Management APIs directly from the Swagger documentation page.
