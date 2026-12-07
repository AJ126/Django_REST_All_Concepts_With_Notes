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

