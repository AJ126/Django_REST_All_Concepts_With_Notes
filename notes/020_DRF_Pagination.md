# Pagination in Django REST Framework (DRF)

## 1. What is Pagination?

**Pagination is the process of splitting a large dataset into smaller pages.**

Whenever we perform a list operation (GET), if the number of records is very large, we should use pagination.

### Real-life example

Suppose our Customer Management System contains 1,000 customer records.

If we return all 1,000 records in a single API response, it may:

- Increase response size.
- Take more time to load data.
- Consume more memory and bandwidth.
- Make the frontend slower.

Instead, we can divide the records into pages.

For example:

- Page 1 → 10 records
- Page 2 → 10 records
- Page 3 → 10 records
- And so on.

This process is called pagination.

## 2. Types of Pagination in DRF

Django REST Framework provides three commonly used pagination classes.

1. `PageNumberPagination`
2. `LimitOffsetPagination`
3. `CursorPagination`

All these classes are available in:

```python
from rest_framework.pagination import *
```

We can also import individual classes:

```python
from rest_framework.pagination import (
    PageNumberPagination,
    LimitOffsetPagination,
    CursorPagination
)
```

## 3. Apply Pagination Globally (All Project Views)

If we want to enable pagination for all generic views and ViewSets in our project, we can configure it globally in `settings.py`.

### Example

```python
REST_FRAMEWORK = {

    'DEFAULT_PAGINATION_CLASS':
        'rest_framework.pagination.PageNumberPagination',

    'PAGE_SIZE': 10,
}
```

### Explanation

- `DEFAULT_PAGINATION_CLASS`: Defines which pagination class should be used by default.
- `PAGE_SIZE`: Defines the default number of records per page.

Now, DRF automatically applies PageNumberPagination to supported list views.

**Example API URLs:**

```text
http://127.0.0.1:8000/customer/
```

Returns the first page.

```text
http://127.0.0.1:8000/customer/?page=2
```

Returns the second page.

**Important:** Global pagination applies to generic views and ViewSets that support pagination. Regular `APIView` does not automatically paginate its response.

## 4. Apply Pagination to a Particular View

If we want to apply pagination only to a specific view, we can use the `pagination_class` attribute.

### Example

```python
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination

class PaginationView(viewsets.ModelViewSet):

    queryset = MyPaginationModel.objects.all()
    serializer_class = MyPaginationModelSerializer

    pagination_class = PageNumberPagination
```

Here, pagination is applied only to this ViewSet.

We can also use a custom pagination class instead of the default class.

## 5. Custom Pagination

DRF allows us to create our own pagination class by inheriting from an existing pagination class.

For example, we can customize:

- Number of records per page.
- Page query parameter.
- Page-size query parameter.
- Maximum number of records per page.
- Last-page keyword.

### Example

Create a file named `paginations.py`.

**paginations.py**

```python
from rest_framework.pagination import PageNumberPagination


class MyPagination(PageNumberPagination):

    page_size = 5

    page_query_param = 'page'

    page_size_query_param = 'num'

    max_page_size = 10

    last_page_strings = ('end',)
```

### Use the custom pagination class in a ViewSet

**views.py**

```python
from rest_framework import viewsets

from app_009_pagination.paginations import MyPagination


class MyCustomPaginationViewSet(viewsets.ModelViewSet):

    queryset = MyPaginationModel.objects.all()
    serializer_class = MyPaginationModelSerializer

    pagination_class = MyPagination
```

### Example API URLs

**Get the first page (5 records):**

```text
http://127.0.0.1:8000/mypagination/
```

**Get the second page:**

```text
http://127.0.0.1:8000/mypagination/?page=2
```

**Get 8 records per page:**

```text
http://127.0.0.1:8000/mypagination/?num=8
```

**Get the last page:**

```text
http://127.0.0.1:8000/mypagination/?page=end
```

The maximum allowed page size is 10 because we configured `max_page_size = 10`.

## 6. Important Attributes of PageNumberPagination

Let's understand the important attributes used in custom pagination.

### 6.1 page_size

It represents the number of records or resources displayed on each page.

Example:

```python
page_size = 5
```

This means each page contains a maximum of 5 records.

It can override the global `PAGE_SIZE` setting for this pagination class.

### 6.2 page_query_param

It specifies the name of the query parameter used to select a page.

The default value is:

```python
page_query_param = 'page'
```

Example:

```text
http://127.0.0.1:8000/customer/?page=2
```

We can customize it:

```python
page_query_param = 'p'
```

Now the URL becomes:

```text
http://127.0.0.1:8000/customer/?p=2
```

### 6.3 page_size_query_param

It specifies the query parameter that allows the client to control the number of records per page.

The default value is `None`, which means clients cannot control page size through a query parameter.

Example:

```python
page_size_query_param = 'num'
```

Now the client can request:

```text
http://127.0.0.1:8000/customer/?num=8
```

This requests 8 records per page.

### 6.4 max_page_size

It specifies the maximum number of records the client can request per page when `page_size_query_param` is enabled.

Example:

```python
page_size_query_param = 'num'
max_page_size = 10
```

If the client requests:

```text
http://127.0.0.1:8000/customer/?num=20
```

DRF limits the requested page size to 10.

**Important:** `max_page_size` is effective when `page_size_query_param` is configured.

### 6.5 last_page_strings

It specifies the keyword or keywords that clients can use to request the last page.

The default value is:

```python
last_page_strings = ('last',)
```

We can customize it:

```python
last_page_strings = ('end',)
```

Now the client can request:

```text
http://127.0.0.1:8000/customer/?page=end
```

This requests the last page.

**Important:** `last_page_strings` accepts a list or tuple of strings. It does not accept a single string as its intended configuration format.

---

# Other Pagination Classes in DRF

## 7. LimitOffsetPagination

`LimitOffsetPagination` is useful when the client wants to retrieve a limited number of records starting from a particular offset.

It uses two query parameters:

- `limit`: Number of records to return.
- `offset`: Number of records to skip before returning results.

### Example

Suppose we have these records:

```text
1. Shiv
2. Parvati
3. Vishu
4. Ram
5. Krishna
6. Gopal
7. Rudra
8. Lakshmi
9. Ganesh
10. Saraswati
```

Now consider this API request:

```text
http://127.0.0.1:8000/customer/?limit=3&offset=2
```

Explanation:

- `limit=3`: Return 3 records.
- `offset=2`: Skip the first 2 records.

The response contains:

```text
3. Vishu
4. Ram
5. Krishna
```

### Configure LimitOffsetPagination globally

In `settings.py`:

```python
REST_FRAMEWORK = {

    'DEFAULT_PAGINATION_CLASS':
        'rest_framework.pagination.LimitOffsetPagination',

    'PAGE_SIZE': 5,
}
```

### Apply LimitOffsetPagination to a particular view

```python
from rest_framework import viewsets
from rest_framework.pagination import LimitOffsetPagination


class MyLimitOffsetViewSet(viewsets.ModelViewSet):

    queryset = MyPaginationModel.objects.all()
    serializer_class = MyPaginationModelSerializer

    pagination_class = LimitOffsetPagination
```

### Important attributes

| Attribute | Purpose |
|---|---|
| `default_limit` | Default number of records to return. |
| `limit_query_param` | Query parameter used to specify the limit. |
| `offset_query_param` | Query parameter used to specify the offset. |
| `max_limit` | Maximum number of records that can be requested. |

Example customization:

```python
from rest_framework.pagination import LimitOffsetPagination


class MyLimitOffsetPagination(LimitOffsetPagination):

    default_limit = 5

    limit_query_param = 'limit'

    offset_query_param = 'offset'

    max_limit = 10
```

**Remember:** `limit` controls how many records are returned, while `offset` controls how many records are skipped.

## 8. CursorPagination

`CursorPagination` is useful when we want to navigate through records using a cursor based on an ordering field.

Instead of using page numbers or record offsets, it uses a cursor to identify where the next set of results should begin.

It is particularly useful for large datasets and frequently changing data.

### Example

Suppose we have employee records and want to retrieve them based on salary.

We can configure ordering:

```python
ordering = 'salary'
```

This sorts records by salary in ascending order.

For descending order:

```python
ordering = '-salary'
```

The minus (`-`) sign indicates descending order.

### Example: Custom Cursor Pagination

Create a class in `paginations.py`:

```python
from rest_framework.pagination import CursorPagination


class MyCursorPagination(CursorPagination):

    page_size = 5

    ordering = 'salary'

    cursor_query_param = 'cursor'
```

### Apply CursorPagination to a ViewSet

```python
from rest_framework import viewsets

from app_009_pagination.paginations import MyCursorPagination


class MyCursorPaginationViewSet(viewsets.ModelViewSet):

    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    pagination_class = MyCursorPagination
```

### Important attributes of CursorPagination

#### 8.1 ordering

It specifies the field used to order the records.

Example:

```python
ordering = 'salary'
```

Ascending order.

```python
ordering = '-salary'
```

Descending order.

For reliable cursor pagination, use an ordering field that provides a consistent and preferably unique ordering. DRF recommends an unchanging, non-nullable, indexed ordering field.

#### 8.2 page_size

It specifies the number of records returned in each page.

Example:

```python
page_size = 5
```

This returns a maximum of 5 records per page.

#### 8.3 cursor_query_param

It specifies the query parameter used to pass the cursor.

The default value is:

```python
cursor_query_param = 'cursor'
```

The response includes pagination links such as:

- `next`
- `previous`

The client follows these links to navigate through the results.

**Important:** CursorPagination does not use normal page numbers like PageNumberPagination. It uses an encoded cursor to navigate through ordered records.

---

# 9. Difference Between Pagination Classes

| Feature | PageNumberPagination | LimitOffsetPagination | CursorPagination |
|---|---|---|---|
| Navigation | Page number | Limit and offset | Cursor |
| Query parameters | `page` | `limit`, `offset` | `cursor` |
| Client can select page | Yes | Yes, using offset | No direct page selection |
| Main use | Normal paginated lists | Skip and retrieve records | Large or frequently changing datasets |
| Ordering requirement | No special cursor ordering requirement | No special cursor ordering requirement | Requires consistent ordering |

## 10. Pagination in Regular APIView

By default, automatic pagination is supported by DRF's generic views and ViewSets.

If we use a regular `APIView`, we must explicitly apply pagination.

Example:

```python
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination

from .models import MyPaginationModel
from .serializers import MyPaginationModelSerializer


class MyAPIView(APIView):

    def get(self, request):

        queryset = MyPaginationModel.objects.all()

        paginator = PageNumberPagination()

        paginator.page_size = 5

        page = paginator.paginate_queryset(
            queryset,
            request,
            view=self
        )

        serializer = MyPaginationModelSerializer(
            page,
            many=True
        )

        return paginator.get_paginated_response(serializer.data)
```

### Explanation

- `PageNumberPagination()`: Creates a pagination object.
- `paginate_queryset()`: Splits the queryset into the requested page.
- `many=True`: Indicates that the serializer receives multiple records.
- `get_paginated_response()`: Returns the paginated response with pagination links and metadata.

---

# 11. Final Summary

| Pagination class | Use when |
|---|---|
| `PageNumberPagination` | We want to divide records into numbered pages. |
| `LimitOffsetPagination` | We want to retrieve a limited number of records starting from a particular offset. |
| `CursorPagination` | We want to navigate through ordered records using a cursor. |

**Remember:**

- Pagination improves API response handling for large datasets.
- `PageNumberPagination` uses page numbers.
- `LimitOffsetPagination` uses limit and offset.
- `CursorPagination` uses a cursor and ordering.
- `pagination_class` applies pagination to a particular view.
- `DEFAULT_PAGINATION_CLASS` configures pagination globally.
- Regular `APIView` requires explicit pagination handling.
