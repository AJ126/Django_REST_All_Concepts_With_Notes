# DRF ViewSets and Generic API Views

# 009. DRF ViewSets — Overview

## 1. What are ViewSets?

A ViewSet groups related API actions in one class. Instead of creating separate view classes for each related endpoint, you organize actions such as listing, retrieving, creating, updating, and deleting together.

ViewSets are commonly connected to URLs using DRF routers.

## 2. ViewSet action names

| Action | Meaning | Common HTTP method |
|---|---|---|
| `list()` | Get all records | GET |
| `retrieve()` | Get one record | GET |
| `create()` | Create a record | POST |
| `update()` | Fully update a record | PUT |
| `partial_update()` | Partially update a record | PATCH |
| `destroy()` | Delete a record | DELETE |

ViewSets use action methods rather than defining `get()` and `post()` methods directly.

## 3. Main ViewSet family

| Class | What it provides |
|---|---|
| `ViewSet` | Action-based structure; you implement the actions |
| `GenericViewSet` | ViewSet actions structure plus `GenericAPIView` facilities |
| `ModelViewSet` | Standard model CRUD actions |
| `ReadOnlyModelViewSet` | Read-only list and detail actions |

Each class has its own note:
- [ViewSet](010_DRF_ViewSet.md)
- [GenericViewSet](011_DRF_GenericViewSet.md)
- [ModelViewSet](012_DRF_ModelViewSet.md)
- [ReadOnlyModelViewSet](013_DRF_ReadOnlyModelViewSet.md)
- [ViewSetMixin](014_DRF_ViewSetMixin.md)

## 4. Why do we use ViewSets?

- To keep related API operations together.
- To reduce repeated view and URL configuration.
- To use routers to generate standard URL patterns.

## 5. When should we use them?

Use ViewSets when your API represents a resource with related actions and you want to organize those actions together, often with a router.

## 6. Important router example

```python
# views.py
from rest_framework.viewsets import ModelViewSet
from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
```

```python
# urls.py
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet

router = DefaultRouter()
router.register("products", ProductViewSet, basename="product")

urlpatterns = router.urls
```

A router maps URL patterns to ViewSet actions. A ViewSet is not connected with `.as_view()` in the same simple way as an APIView; routers are the common approach.

## 7. Memory tip

**ViewSets = related API actions grouped together, commonly connected using routers.**

---

# ViewSets and Generic API Views in Django REST Framework (DRF)

## 1. What is a ViewSet?

A **ViewSet** is an alternative way to develop API endpoints in Django REST Framework.

In `APIView`, we use HTTP method names as functions, such as:

- `get()` – to retrieve data
- `post()` – to create data
- `put()` – to update complete data
- `patch()` – to update partial data
- `delete()` – to delete data

But in a `ViewSet`, we use action names such as:

- `list()`
- `retrieve()`
- `create()`
- `update()`
- `partial_update()`
- `destroy()`

### ViewSet action mapping

| ViewSet action | HTTP method | Purpose |
|---|---|---|
| `list()` | GET | Get all records |
| `retrieve()` | GET | Get one specific record |
| `create()` | POST | Create a new record |
| `update()` | PUT | Update the complete record |
| `partial_update()` | PATCH | Update selected fields |
| `destroy()` | DELETE | Delete a record |

**Important:** The HTTP methods are mapped to ViewSet actions by a router or by explicitly configuring `as_view()`.

## 2. Why do we use ViewSets?

With `APIView`, we generally write separate methods for each HTTP operation.

ViewSets provide an action-based structure. They can reduce repeated code, especially when working with standard CRUD operations.

### When are ViewSets a good choice?

- When developing simple CRUD APIs for database models.
- When managing predefined resources.
- When performing standard operations with minimal customization.
- When we want to reduce repetitive API code.

For complex business operations, such as combining multiple data sources or calling external APIs, an `APIView` or a customized ViewSet may be more suitable.

## 3. Basic ViewSet Example

Let's create a simple ViewSet that returns a list of records.

**views.py**

```python
from rest_framework import viewsets
from rest_framework.response import Response


class MyViewSet(viewsets.ViewSet):

    def list(self, request):
        info = [
            {"name": "Shiv", "age": 30},
            {"name": "Parvati", "age": 25}
        ]

        return Response(info)
```

### Explanation

- `viewsets.ViewSet`: Creates a ViewSet class.
- `list()`: Handles the operation for retrieving a collection of records.
- `request`: Contains information about the incoming request.
- `Response()`: Returns the API response.

**Important:** A basic `ViewSet` does not automatically implement all CRUD operations. We write the required action methods ourselves.

## 4. What is a Router in DRF?

In APIView, we manually configure URL patterns for our views.

For ViewSets, Django REST Framework provides **Routers** to automatically generate URL patterns.

A router connects ViewSet actions with their corresponding URLs and HTTP methods.

DRF provides two commonly used routers:

- `SimpleRouter`
- `DefaultRouter`

The `DefaultRouter` also provides an API root view that lists the registered endpoints.

### Registering a ViewSet with DefaultRouter

**urls.py**

```python
from django.urls import include, path
from rest_framework import routers
from app_006_viewSet import views


# Create a router
router = routers.DefaultRouter()

# Register the ViewSet
router.register(
    r'myviewset',
    views.MyViewSet,
    basename='myviewset'
)

urlpatterns = [
    path('', include(router.urls)),
]
```

### Explanation

- `DefaultRouter()`: Creates a router.
- `register()`: Registers a ViewSet with the router.
- `r'myviewset'`: URL prefix for the ViewSet.
- `views.MyViewSet`: The ViewSet class.
- `basename`: The base name used for generated URL names.
- `include(router.urls)`: Adds the generated URLs to the project's URL configuration.

**Note:** `basename` can be omitted when the router can automatically determine it from the ViewSet's `queryset`. If it cannot determine the name, you must provide `basename`.

### Common URLs generated by the router

For a standard CRUD ViewSet, the router generates routes similar to these:

| URL | HTTP method | ViewSet action |
|---|---|---|
| `/myviewset/` | GET | `list()` |
| `/myviewset/` | POST | `create()` |
| `/myviewset/1/` | GET | `retrieve()` |
| `/myviewset/1/` | PUT | `update()` |
| `/myviewset/1/` | PATCH | `partial_update()` |
| `/myviewset/1/` | DELETE | `destroy()` |

These detail routes are available when the corresponding actions are implemented or provided by the ViewSet class.

## 5. Difference Between APIView and ViewSet

| APIView | ViewSet |
|---|---|
| Present in `rest_framework.views`. | Present in `rest_framework.viewsets`. |
| Uses HTTP method names such as `get()`, `post()`, `put()`, `patch()` and `delete()`. | Uses action names such as `list()`, `retrieve()`, `create()`, `update()`, `partial_update()` and `destroy()`. |
| We normally configure URLs manually. | Routers can generate URL patterns automatically. |
| We generally write the request-handling logic ourselves. | The amount of code depends on the ViewSet class used. |
| Provides direct control over HTTP method handling. | Provides an action-based structure. |
| Suitable for complex or customized API operations. | Suitable for standard CRUD APIs. |

**Important:** A basic `ViewSet` requires you to implement its actions. A `ModelViewSet` provides standard CRUD implementations using Django model and serializer information.

---

# Generic API Views in DRF

## 6. What are Generic API Views?

Generic API Views are ready-made classes provided by Django REST Framework.

They help us develop common API operations without writing all the logic manually.

For example:

- Get all records.
- Get one record.
- Create a record.
- Update a record.
- Delete a record.

These classes are available in:

```python
from rest_framework import generics
```

Most generic concrete views combine two important things:

1. `GenericAPIView`
2. One or more mixins

`GenericAPIView` provides common functionality such as queryset handling, serializer handling and object lookup.

Mixins provide the logic for operations such as listing, creating, updating and deleting records.

## 7. ListAPIView

**ListAPIView** is used when we want to retrieve a list of records.

It provides a read-only collection endpoint and handles GET requests.

It is built using:

- `GenericAPIView`
- `ListModelMixin`

### Example

**views.py**

```python
from rest_framework import generics

# Get all records using ListAPIView
class MyListAPIView(generics.ListAPIView):

    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
```

**urls.py**

```python
path(
    'mylistapiview/',
    views.MyListAPIView.as_view(),
    name='mylistapiview'
),
```

### Explanation

- `queryset`: Retrieves all records from the database.
- `serializer_class`: Converts model records into API response data.
- `as_view()`: Converts the class-based view into a Django view function.

**HTTP method:** GET

## 8. Implement Search Using ListAPIView

If we want to filter records based on user input, we can override the `get_queryset()` method.

### Example

```python
class MyListAPIViewWithSearchFilter(generics.ListAPIView):

    serializer_class = myViewSetModelSerializer

    def get_queryset(self):

        queryset = myViewSetModel.objects.all()

        name = self.request.query_params.get('name')

        if name:
            queryset = queryset.filter(name__icontains=name)

        return queryset
```

### Explanation

- `get_queryset()`: Returns the queryset used by the view.
- `self.request.query_params`: Reads query parameters from the URL.
- `name`: Gets the search value provided by the user.
- `filter()`: Filters database records.
- `name__icontains`: Finds records where the name contains the supplied text, without case sensitivity.

### Example API URL

```text
http://127.0.0.1:8000/mylistapiview/?name=shiv
```

This returns records whose names contain `shiv`, regardless of letter case.

**Note:** If you use `filter(name=name)`, it performs an exact match instead of a partial search.

## 9. CreateAPIView

**CreateAPIView** is used to create a new record.

It provides a POST method handler.

It is built using:

- `GenericAPIView`
- `CreateModelMixin`

### Example

```python
class MyCreateAPIView(generics.CreateAPIView):

    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
```

**urls.py**

```python
path(
    'mycreateapiview/',
    views.MyCreateAPIView.as_view(),
    name='mycreateapiview'
),
```

**HTTP method:** POST

The incoming data is validated by the serializer before the record is saved.

## 10. RetrieveAPIView

**RetrieveAPIView** is used to retrieve a single record from the database.

It provides a read-only endpoint and handles GET requests.

It is built using:

- `GenericAPIView`
- `RetrieveModelMixin`

### Example

```python
class MyRetrieveAPIView(generics.RetrieveAPIView):

    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
```

**urls.py**

```python
path(
    'myretrieveapiview/<int:pk>/',
    views.MyRetrieveAPIView.as_view(),
    name='myretrieveapiview'
),
```

**HTTP method:** GET

### Important: Understanding pk and id

By default, DRF uses `pk` as the lookup field.

For example:

```python
path('employee/<int:pk>/', views.EmployeeDetailAPIView.as_view())
```

If the URL does not provide the expected keyword argument, you may get an error similar to:

```text
Expected view EmployeeDetailAPIView to be called with a URL
keyword argument named "pk".
```

To fix this, either use `pk` in the URL or configure the view to use another lookup field.

## 11. UpdateAPIView

**UpdateAPIView** is used to update a single existing record.

It provides:

- PUT – Complete update.
- PATCH – Partial update.

It is built using:

- `GenericAPIView`
- `UpdateModelMixin`

### Example

```python
class MyUpdateAPIView(generics.UpdateAPIView):

    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
    lookup_field = 'id'
```

**urls.py**

```python
path(
    'myupdateapiview/<int:id>/',
    views.MyUpdateAPIView.as_view(),
    name='myupdateapiview'
),
```

**HTTP methods:** PUT and PATCH

### Explanation

- `lookup_field = 'id'`: Tells DRF to find the record using its `id` field.
- `<int:id>`: Passes the ID from the URL to the view.
- PUT: Updates the complete record.
- PATCH: Updates only the supplied fields.

The URL keyword argument must match the configured lookup keyword. By default, the lookup field and URL keyword are both `pk`.

## 12. DestroyAPIView

**DestroyAPIView** is used to delete a single record from the database.

It provides a DELETE method handler.

It is built using:

- `GenericAPIView`
- `DestroyModelMixin`

### Example

```python
class MyDestroyAPIView(generics.DestroyAPIView):

    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
    lookup_field = 'id'
```

**urls.py**

```python
path(
    'mydestroyapiview/<int:id>/',
    views.MyDestroyAPIView.as_view(),
    name='mydestroyapiview'
),
```

**HTTP method:** DELETE

The record is identified using its ID and deleted from the database.

---

# Combined Generic API Views

DRF also provides generic classes that combine multiple operations in a single view.

## 13. ListCreateAPIView

**ListCreateAPIView** is used to retrieve all records and create new records.

It provides:

- GET – Retrieve all records.
- POST – Create a new record.

### Example

```python
class MyListCreateAPIView(generics.ListCreateAPIView):

    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
```

**urls.py**

```python
path(
    'mylistcreateapiview/',
    views.MyListCreateAPIView.as_view(),
    name='mylistcreateapiview'
),
```

## 14. RetrieveUpdateAPIView

**RetrieveUpdateAPIView** is used to retrieve and update a single record.

It provides:

- GET – Retrieve a record.
- PUT – Update the complete record.
- PATCH – Update selected fields.

### Example

```python
class MyRetrieveUpdateAPIView(generics.RetrieveUpdateAPIView):

    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
    lookup_field = 'id'
```

**urls.py**

```python
path(
    'myretrieveupdateapiview/<int:id>/',
    views.MyRetrieveUpdateAPIView.as_view(),
    name='myretrieveupdateapiview'
),
```

## 15. RetrieveDestroyAPIView

**RetrieveDestroyAPIView** is used to retrieve and delete a single record.

It provides:

- GET – Retrieve a record.
- DELETE – Delete a record.

### Example

```python
class MyRetrieveDestroyAPIView(generics.RetrieveDestroyAPIView):

    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
    lookup_field = 'id'
```

**urls.py**

```python
path(
    'myretrievedestroyapiview/<int:id>/',
    views.MyRetrieveDestroyAPIView.as_view(),
    name='myretrievedestroyapiview'
),
```

## 16. RetrieveUpdateDestroyAPIView

**RetrieveUpdateDestroyAPIView** is used to retrieve, update and delete a single record.

It provides:

- GET – Retrieve a record.
- PUT – Update the complete record.
- PATCH – Update selected fields.
- DELETE – Delete a record.

### Example

```python
class MyRetrieveUpdateDestroyAPIView(
    generics.RetrieveUpdateDestroyAPIView
):

    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
    lookup_field = 'id'
```

**urls.py**

```python
path(
    'myretrieveupdatedestroyapiview/<int:id>/',
    views.MyRetrieveUpdateDestroyAPIView.as_view(),
    name='myretrieveupdatedestroyapiview'
),
```

---

# 17. Summary of Generic API Views

| Generic API View | HTTP methods | Purpose |
|---|---|---|
| `ListAPIView` | GET | Get all records |
| `RetrieveAPIView` | GET | Get one record |
| `CreateAPIView` | POST | Create a record |
| `UpdateAPIView` | PUT, PATCH | Update a record |
| `DestroyAPIView` | DELETE | Delete a record |
| `ListCreateAPIView` | GET, POST | Get all records and create a record |
| `RetrieveUpdateAPIView` | GET, PUT, PATCH | Get and update one record |
| `RetrieveDestroyAPIView` | GET, DELETE | Get and delete one record |
| `RetrieveUpdateDestroyAPIView` | GET, PUT, PATCH, DELETE | Get, update and delete one record |

## 18. Final Understanding

There are different ways to build APIs in Django REST Framework.

| Approach | When to use |
|---|---|
| `APIView` | When you need direct control over HTTP methods and custom API logic. |
| `ViewSet` | When you want an action-based structure and are comfortable implementing the actions yourself. |
| `ModelViewSet` | When you need standard CRUD operations for a model with less code. |
| Generic API Views | When you need specific ready-made operations such as listing, creating, retrieving, updating or deleting records. |

**Remember:**

- `APIView` uses HTTP method functions.
- `ViewSet` uses action functions.
- `ModelViewSet` provides standard CRUD actions.
- Generic API Views provide ready-made classes for common API operations.
- Routers automatically configure URLs for ViewSets.
