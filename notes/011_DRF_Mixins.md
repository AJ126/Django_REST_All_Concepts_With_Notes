# DRF Mixins

# Mixins in Django REST Framework (DRF)

## 1. What are Mixins?

**Mixins are reusable classes that provide common functionality to other classes.**

In Django REST Framework, mixins provide ready-made methods for common API operations, such as:

- Getting all records.
- Creating a new record.
- Retrieving a single record.
- Updating a record.
- Deleting a record.

Instead of writing the same logic again and again, we can reuse the functionality provided by mixins.

### Real-life example

Suppose we are developing a Customer Management System.

We need to perform these operations:

- Display all customers.
- Add a new customer.
- View one customer.
- Update customer details.
- Delete a customer.

Instead of writing all these operations manually, we can use DRF mixins.

## 2. Importing Mixins

DRF provides several mixin classes in the `rest_framework.mixins` module.

```python
from rest_framework.mixins import *
```

However, it is generally better to import only the mixins we need.

For example:

```python
from rest_framework.mixins import (
    ListModelMixin,
    CreateModelMixin,
    RetrieveModelMixin,
    UpdateModelMixin,
    DestroyModelMixin
)
```

## 3. Types of Mixins in DRF

DRF provides five commonly used model mixins.

1. `ListModelMixin`
2. `CreateModelMixin`
3. `RetrieveModelMixin`
4. `UpdateModelMixin`
5. `DestroyModelMixin`

Let's understand each one.

## 4. ListModelMixin

**ListModelMixin** is used to retrieve a list of records from the database.

It provides the `list()` method.

### Method signature

```python
list(request, *args, **kwargs)
```

**Purpose:**

- Retrieves multiple records.
- Serializes the records.
- Returns the serialized data in the API response.
- Commonly used to implement a GET collection endpoint.

Example:

```python
from rest_framework.mixins import ListModelMixin
from rest_framework.generics import GenericAPIView

class CustomerListAPIView(ListModelMixin, GenericAPIView):

    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)
```

**HTTP method:** GET

## 5. CreateModelMixin

**CreateModelMixin** is used to create a new model instance in the database.

It provides the `create()` method.

### Method signature

```python
create(request, *args, **kwargs)
```

**Purpose:**

- Receives incoming data.
- Validates the data using the serializer.
- Saves the new record if validation succeeds.
- Returns the created record in the API response.

Example:

```python
from rest_framework.mixins import CreateModelMixin
from rest_framework.generics import GenericAPIView

class CustomerCreateAPIView(CreateModelMixin, GenericAPIView):

    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
```

**HTTP method:** POST

## 6. RetrieveModelMixin

**RetrieveModelMixin** is used to retrieve a single record from the database.

It provides the `retrieve()` method.

### Method signature

```python
retrieve(request, *args, **kwargs)
```

**Purpose:**

- Finds a specific record using its lookup value, usually its primary key.
- Serializes the record.
- Returns the record in the API response.

Example:

```python
from rest_framework.mixins import RetrieveModelMixin
from rest_framework.generics import GenericAPIView

class CustomerDetailAPIView(RetrieveModelMixin, GenericAPIView):

    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)
```

**Example URL:**

```text
http://127.0.0.1:8000/customer/1/
```

**HTTP method:** GET

## 7. UpdateModelMixin

**UpdateModelMixin** is used to update an existing model instance.

It provides two methods:

1. `update()`
2. `partial_update()`

### A. update()

The `update()` method is used for complete updates.

### Method signature

```python
update(request, *args, **kwargs)
```

**HTTP method:** PUT

### B. partial_update()

The `partial_update()` method is used for partial updates.

### Method signature

```python
partial_update(request, *args, **kwargs)
```

**HTTP method:** PATCH

### Example

```python
from rest_framework.mixins import UpdateModelMixin
from rest_framework.generics import GenericAPIView

class CustomerUpdateAPIView(UpdateModelMixin, GenericAPIView):

    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)
```

**Important difference:**

- PUT: Used to update the complete resource.
- PATCH: Used to update selected fields of a resource.

## 8. DestroyModelMixin

**DestroyModelMixin** is used to delete a model instance from the database.

It provides the `destroy()` method.

### Method signature

```python
destroy(request, *args, **kwargs)
```

**Purpose:**

- Finds the record using its lookup value.
- Deletes the record from the database.
- Returns an HTTP response indicating successful deletion.

Example:

```python
from rest_framework.mixins import DestroyModelMixin
from rest_framework.generics import GenericAPIView

class CustomerDeleteAPIView(DestroyModelMixin, GenericAPIView):

    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)
```

**HTTP method:** DELETE

---

## 9. Summary of All Mixins

| Mixin | Method provided | HTTP method | Purpose |
|---|---|---|---|
| `ListModelMixin` | `list()` | GET | Get all records |
| `CreateModelMixin` | `create()` | POST | Create a new record |
| `RetrieveModelMixin` | `retrieve()` | GET | Get one record |
| `UpdateModelMixin` | `update()` | PUT | Update a complete record |
| `UpdateModelMixin` | `partial_update()` | PATCH | Update selected fields |
| `DestroyModelMixin` | `destroy()` | DELETE | Delete a record |

## 10. Important Points to Remember

- Mixins are reusable classes.
- DRF provides five commonly used model mixins.
- Mixins provide ready-made action methods.
- Mixins are commonly combined with `GenericAPIView`.
- `GenericAPIView` provides common functionality such as queryset handling, serializer handling and object lookup.
- We connect HTTP methods such as GET, POST, PUT, PATCH and DELETE to the appropriate mixin methods.

**Remember this simple mapping:**

```text
GET       → list() / retrieve()
POST      → create()
PUT       → update()
PATCH     → partial_update()
DELETE    → destroy()
```

---

# 007. DRF Mixins

## 1. What are they?

DRF mixins are reusable classes that provide ready-made methods for common database operations.

A mixin supplies an operation, but it is not normally a complete API view by itself. Mixins are commonly combined with `GenericAPIView`.

## 2. Five important model mixins

| Mixin | Method it provides | Purpose |
|---|---|---|
| `ListModelMixin` | `list()` | Get a list of records |
| `CreateModelMixin` | `create()` | Create a record |
| `RetrieveModelMixin` | `retrieve()` | Get one record |
| `UpdateModelMixin` | `update()` and `partial_update()` | Update a record |
| `DestroyModelMixin` | `destroy()` | Delete a record |

## 3. Example: list and create

```python
from rest_framework.generics import GenericAPIView
from rest_framework.mixins import ListModelMixin, CreateModelMixin
from .models import Product
from .serializers import ProductSerializer

class ProductListCreateAPIView(
    GenericAPIView,
    ListModelMixin,
    CreateModelMixin,
):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)
```

## 4. How does this work?

- `GenericAPIView` provides queryset and serializer facilities.
- `ListModelMixin` provides the `list()` operation.
- `CreateModelMixin` provides the `create()` operation.
- You connect HTTP methods to the mixin methods in your class.

## 5. Why do we use them?

- To avoid writing common CRUD logic repeatedly.
- To choose only the operations the endpoint needs.
- To retain control over how the operations are connected to HTTP methods.

## 6. When should we use them?

Use mixins with `GenericAPIView` when you want selected ready-made CRUD operations but still want to design the view yourself.

## 7. Important points

- Mixins are reusable building blocks, not usually standalone endpoints.
- The mixin methods are `list`, `create`, `retrieve`, `update`, `partial_update`, and `destroy`.
- You decide which HTTP method calls which mixin method.
- Concrete generic views already combine the common mixins with `GenericAPIView` for you.

## 8. Memory tip

**Mixins = individual ready-made operations that you combine as needed.**

---

## 1. What is a Mixin?

A **Mixin** is a reusable class that provides specific functionality to another class through inheritance.

We use mixins to avoid writing the same code repeatedly.

### Real-life example

Suppose we are developing a Customer Management System. We need to perform the following operations:

1. Display all customer records.
2. Retrieve a single customer record.
3. Create a new customer record.
4. Update an existing customer record.
5. Delete a customer record.

If we write the same logic repeatedly in different views, our code becomes lengthy and difficult to maintain.

Instead, we can use mixins to reuse common functionality.

### Important points about Mixins

- Mixins are a design pattern used to share reusable functionality between classes.
- They commonly work through inheritance.
- They help us avoid code duplication.
- A mixin is generally designed to be combined with another class rather than used independently.
- Mixins can be used with multiple inheritance in Python.
- A mixin can contain methods, class variables, and even instance variables when required.
- Mixins can also inherit from other classes.
- Languages such as Python and Ruby support multiple class inheritance. Languages such as Java and C# do not support traditional multiple class inheritance, but they provide other approaches, such as interfaces, to achieve similar reuse.

**Note:** A mixin is not a special or restricted version of multiple inheritance. It is a reusable class designed to add a particular capability to another class.

---

## 2. Built-in Mixins in Django REST Framework

Django REST Framework provides five commonly used built-in mixins.

These mixins provide reusable methods for performing CRUD operations.

| Mixin | HTTP Method | Purpose | Method |
|---|---|---|---|
| ListModelMixin | GET | Retrieve all records | `.list()` |
| RetrieveModelMixin | GET | Retrieve a single record | `.retrieve()` |
| CreateModelMixin | POST | Create a new record | `.create()` |
| UpdateModelMixin | PUT / PATCH | Update an existing record | `.update()` / `.partial_update()` |
| DestroyModelMixin | DELETE | Delete an existing record | `.destroy()` |

To use these mixins, we generally combine them with `GenericAPIView`.

## 3. GenericAPIView

`GenericAPIView` is a class provided by Django REST Framework.

It provides common functionality required when creating API views.

Some important features include:

- `queryset`: Defines which model records should be accessed.
- `serializer_class`: Defines which serializer should be used.
- Object lookup: Helps retrieve a particular object.
- Request handling support: Provides common functionality for working with API requests.

**Important:** Mixins provide methods for CRUD operations, while `GenericAPIView` provides common API functionality. We connect them by defining HTTP method handlers such as `get()`, `post()`, `put()`, and `delete()`.

### 3.1 ListModelMixin

`ListModelMixin` is used to retrieve all records from the database.

- HTTP method: GET
- Method provided by mixin: `.list()`

**Example:**

```python
from rest_framework import generics, mixins
from .models import Customer
from .serializers import CustomerSerializer

class CustomerListView(
    mixins.ListModelMixin,
    generics.GenericAPIView
):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

    def get(self, request, *args, **kwargs):
        return self.list(request)
```

**Explanation:**

- `ListModelMixin` provides the `.list()` method.
- `GenericAPIView` provides common API functionality.
- `queryset` defines the records to retrieve.
- `serializer_class` defines how the records should be converted into JSON-compatible data.
- The `get()` method calls `.list()` to return all customer records.

### 3.2 RetrieveModelMixin

`RetrieveModelMixin` is used to retrieve a single record using its primary key.

- HTTP method: GET
- Method provided by mixin: `.retrieve()`

**Example:**

```python
from rest_framework import generics, mixins
from .models import Customer
from .serializers import CustomerSerializer

class CustomerRetrieveView(
    mixins.RetrieveModelMixin,
    generics.GenericAPIView
):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)
```

**Explanation:**

- `RetrieveModelMixin` provides the `.retrieve()` method.
- We pass `request`, `args`, and `kwargs` to the method.
- The primary key is generally passed through the URL.
- The mixin retrieves the matching record and returns its serialized data.

Example URL:

```text
http://127.0.0.1:8000/customer/1/
```

Here, `1` is the primary key of the customer record.

### 3.3 CreateModelMixin

`CreateModelMixin` is used to create a new record in the database.

- HTTP method: POST
- Method provided by mixin: `.create()`

**Example:**

```python
from rest_framework import generics, mixins
from .models import Customer
from .serializers import CustomerSerializer

class CustomerCreateView(
    mixins.CreateModelMixin,
    generics.GenericAPIView
):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

    def post(self, request, *args, **kwargs):
        return self.create(request)
```

**Explanation:**

- `CreateModelMixin` provides the `.create()` method.
- The `post()` method calls `.create()`.
- The mixin passes incoming request data to the serializer.
- The serializer validates the data and saves the new record if it is valid.

### 3.4 UpdateModelMixin

`UpdateModelMixin` is used to update an existing record.

It supports two types of updates:

1. PUT – Used for a complete update of a resource.
2. PATCH – Used for a partial update of a resource.

Methods provided by the mixin:

- `.update()` – Handles a regular update.
- `.partial_update()` – Handles a partial update.

**Example:**

```python
from rest_framework import generics, mixins
from .models import Customer
from .serializers import CustomerSerializer

class CustomerUpdateView(
    mixins.UpdateModelMixin,
    generics.GenericAPIView
):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)
```

**Explanation:**

- `UpdateModelMixin` provides both update methods.
- The `put()` method calls `.update()`.
- The `patch()` method calls `.partial_update()`.
- The record is identified using its primary key.

### 3.5 DestroyModelMixin

`DestroyModelMixin` is used to delete an existing record from the database.

- HTTP method: DELETE
- Method provided by mixin: `.destroy()`

**Example:**

```python
from rest_framework import generics, mixins
from .models import Customer
from .serializers import CustomerSerializer

class CustomerDeleteView(
    mixins.DestroyModelMixin,
    generics.GenericAPIView
):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)
```

**Explanation:**

- `DestroyModelMixin` provides the `.destroy()` method.
- The `delete()` method calls `.destroy()`.
- The record is identified using its primary key.
- The matching record is deleted from the database.

---

## 4. Advantages of Mixins

1. **Code Reusability:** We can reuse the same functionality in multiple views.
2. **Less Code Duplication:** We do not need to write the same CRUD logic repeatedly.
3. **Easy Maintenance:** Changes to shared functionality can be made in one place.
4. **Flexibility:** We can combine different mixins according to our requirements.
5. **Clean Code:** Our views become shorter and easier to understand.

---
