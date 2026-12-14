# DRF – Filtering, Searching and Ordering

## 1. What is Filtering?

Filtering means retrieving only those records that match a particular condition.

For example, suppose we have 100 customer records in our database.

- If we want customers whose name contains `Shiv`, we use searching.
- If we want customers from Pune, we use filtering.
- If we want to arrange customers alphabetically by name, we use ordering.

DRF provides different ways to implement these operations.

We can implement filtering and searching using:

1. Plain Django filtering (Vanilla Filtering).
2. DRF's built-in filter backends.
3. The third-party `django-filter` package.

---

## 2. Plain Django Filtering (Vanilla Filtering)

We can implement filtering manually by overriding the `get_queryset()` method in our view class.

### Example

**views.py**

```python
from rest_framework import generics

class MySearchFilterView(generics.ListAPIView):

    serializer_class = MyPaginationModelSerializer

    def get_queryset(self):
        queryset = MyPaginationModel.objects.all()

        name = self.request.query_params.get('name')

        if name:
            queryset = queryset.filter(name__icontains=name)

        return queryset
```

### API endpoint

```text
http://localhost:8000/filteringapi/mysearchfilter/?name=shiv
```

This endpoint returns records whose name contains `shiv`.

### How does it work?

1. `get_queryset()` retrieves all records.
2. `request.query_params.get('name')` reads the `name` parameter from the URL.
3. `filter(name__icontains=name)` filters records whose name contains the given value, without case sensitivity.
4. The filtered queryset is returned.

### Limitation of Vanilla Filtering

- We have to write filtering logic manually.
- Complex filtering conditions can become difficult to manage.
- Implementing multiple search fields requires additional code.
- We have to maintain the filtering logic ourselves.

To simplify these operations, we can use DRF's built-in filter backends or the `django-filter` package.

---

## 3. DRF Built-in Filtering

Django REST Framework provides built-in filter backends for searching and ordering.

The important classes are:

1. `SearchFilter`
2. `OrderingFilter`

These classes are available in:

```python
from rest_framework import filters
```

### Configure filter backends globally

We can configure filter backends inside the `REST_FRAMEWORK` dictionary in `settings.py`.

**settings.py**

```python
REST_FRAMEWORK = {

    'DEFAULT_FILTER_BACKENDS': [
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],

    'SEARCH_PARAM': 'search',

    'ORDERING_PARAM': 'ordering',
}
```

Explanation:

- `DEFAULT_FILTER_BACKENDS`: Defines which filter backends should be used by default.
- `SEARCH_PARAM`: Defines the URL parameter used for searching. Its default value is `search`.
- `ORDERING_PARAM`: Defines the URL parameter used for ordering. Its default value is `ordering`.

These global filter backends are applied to compatible generic views and ViewSets.

**Note:** Regular `APIView` classes do not automatically apply these filter backends. You must implement the filtering logic yourself or explicitly use the filtering methods.

---

## 4. SearchFilter – Searching Records

`SearchFilter` is used to search records based on one or more model fields.

We have to define `search_fields` inside our view class.

### Example

**views.py**

```python
from rest_framework import generics

class MySearchFilterView(generics.ListAPIView):

    queryset = MyPaginationModel.objects.all()

    serializer_class = MyPaginationModelSerializer

    search_fields = ['name', 'description']
```

Here:

- `search_fields` specifies the model fields in which DRF should search.
- The search parameter is `search` by default.
- We can search using one field or multiple fields.

### API endpoint

```text
http://localhost:8000/filteringapi/mysearchfilter/?search=shiva
```

DRF searches for `shiva` in both `name` and `description`.

### Search field lookup prefixes

DRF supports different lookup prefixes to control how searching works.

| Prefix | Lookup type | Meaning |
|---|---|---|
| No prefix | `icontains` | Case-insensitive contains |
| `=` | `iexact` | Case-insensitive exact match |
| `^` | `istartswith` | Case-insensitive starts with |
| `@` | `search` | Full-text search (PostgreSQL) |
| `$` | `iregex` | Case-insensitive regular expression |

### Example 1: Default search

```python
search_fields = ['no']
```

URL:

```text
http://localhost:8000/filteringapi/mysearchfilter/?search=2
```

Returns records where the `no` field contains `2`.

For example, values such as `2`, `12`, and `25` may match.

### Example 2: Exact match

```python
search_fields = ['=no']
```

URL:

```text
http://localhost:8000/filteringapi/mysearchfilter/?search=2
```

Returns records where the `no` field exactly matches `2`, ignoring case where applicable.

### Example 3: Starts with

```python
search_fields = ['^no']
```

URL:

```text
http://localhost:8000/filteringapi/mysearchfilter/?search=2
```

Returns records where the `no` field starts with `2`.

**Important:** The `@` lookup is intended for PostgreSQL full-text search. The `$` lookup uses regular expressions. Use these only when they are appropriate for your database and search requirements.

---

## 5. OrderingFilter – Ordering Records

Ordering means arranging records in ascending or descending order based on a particular model field.

For example:

- Arrange customers alphabetically by name.
- Arrange products by price.
- Arrange records by creation date.

DRF provides the `OrderingFilter` class to implement this functionality.

### Configure ordering globally

**settings.py**

```python
REST_FRAMEWORK = {

    'DEFAULT_FILTER_BACKENDS': [
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],

    'SEARCH_PARAM': 'search',

    'ORDERING_PARAM': 'ordering',
}
```

The default ordering parameter is `ordering`.

### Example

**views.py**

```python
from rest_framework import generics

class MySearchFilterView(generics.ListAPIView):

    queryset = MyPaginationModel.objects.all()

    serializer_class = MyPaginationModelSerializer

    search_fields = ['name', 'description']

    ordering_fields = ['name', 'description']
```

Here:

- `search_fields` specifies the fields that can be searched.
- `ordering_fields` specifies the fields that users are allowed to use for ordering.

### Ordering in ascending order

URL:

```text
http://localhost:8000/filteringapi/mysearchfilter/?ordering=name
```

Records are arranged by `name` in ascending order.

For example:

```text
Gopal
Krishna
Parvati
Shiv
Vishu
```

### Ordering in descending order

To arrange records in descending order, add a minus (`-`) before the field name.

URL:

```text
http://localhost:8000/filteringapi/mysearchfilter/?ordering=-name
```

Records are arranged by `name` in descending order.

For example:

```text
Vishu
Shiv
Parvati
Krishna
Gopal
```

### Ordering using multiple fields

We can also order records using multiple fields.

URL:

```text
http://localhost:8000/filteringapi/mysearchfilter/?ordering=name,description
```

DRF first orders records by `name`. If multiple records have the same name, it uses `description` as the next ordering field.

We can also use descending order for individual fields:

```text
http://localhost:8000/filteringapi/mysearchfilter/?ordering=-name,description
```

### Set default ordering

We can define default ordering in our view class using the `ordering` attribute.

```python
class MySearchFilterView(generics.ListAPIView):

    queryset = MyPaginationModel.objects.all()

    serializer_class = MyPaginationModelSerializer

    search_fields = ['name', 'description']

    ordering_fields = ['name', 'description']

    ordering = ['name']
```

If the user does not provide an `ordering` parameter, records are ordered by `name` by default.

### Restrict ordering fields

It is good practice to define `ordering_fields` explicitly.

For example:

```python
ordering_fields = ['name', 'description']
```

This prevents users from ordering by other model fields through the API.

If `ordering_fields` is not defined, DRF uses its default behavior, which can allow ordering on readable serializer fields.

---

## 6. django-filter – Advanced Filtering

DRF's built-in `SearchFilter` is useful for text searching, but sometimes we need more specific filtering conditions.

For example:

- Find customers whose city is Pune.
- Find products whose price is greater than 500.
- Find records created between two dates.
- Find customers whose age is between 20 and 30.

For these requirements, we can use the third-party `django-filter` package.

### Step 1: Install django-filter

```bash
pip install django-filter
```

### Step 2: Add django_filters to INSTALLED_APPS

**settings.py**

```python
INSTALLED_APPS = [

    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'rest_framework',
    'django_filters',
]
```

### Step 3: Configure the filter backend

**settings.py**

```python
REST_FRAMEWORK = {

    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],

}
```

### Step 4: Configure filtering in the view

We can use `filterset_fields` to specify which model fields can be filtered.

**views.py**

```python
from rest_framework import generics

class MyAdvancedFilterView(generics.ListAPIView):

    queryset = MyPaginationModel.objects.all()

    serializer_class = MyPaginationModelSerializer

    filterset_fields = ['name', 'description']
```

### API endpoint

```text
http://localhost:8000/filteringapi/advanced/?name=Shiv
```

This returns records where the `name` field exactly matches `Shiv` by default.

We can also use lookup expressions.

For example:

```python
filterset_fields = {
    'name': ['exact', 'icontains'],
}
```

URLs:

```text
?name=Shiv
```

```text
?name__icontains=shiv
```

The first performs an exact match. The second performs a case-insensitive contains search.

**Note:** For more complex filtering, we can create a custom `FilterSet` class and define individual filters, such as price ranges and date ranges.

---

## 7. Difference Between SearchFilter, OrderingFilter and django-filter

| Feature | Purpose | Example |
|---|---|---|
| `SearchFilter` | Search text in specified fields | `?search=Shiv` |
| `OrderingFilter` | Sort records | `?ordering=name` |
| `DjangoFilterBackend` | Filter records using specific conditions | `?name=Shiv` |

### When should we use them?

- Use `SearchFilter` when users need a search box.
- Use `OrderingFilter` when users need sorting.
- Use `django-filter` when users need field-specific filtering and complex conditions.
- Use vanilla filtering when the filtering requirement is small and specific to one view.

## 8. Important Points to Remember

1. `get_queryset()` can be overridden to implement manual filtering.
2. `SearchFilter` is used for searching text in model fields.
3. `search_fields` defines which fields are searchable.
4. The default search lookup is `icontains`.
5. `=` means case-insensitive exact match.
6. `^` means case-insensitive starts with.
7. `OrderingFilter` is used to sort records.
8. `ordering_fields` defines which fields users can order by.
9. Use `-` before a field name for descending order.
10. `ordering` can define the default ordering.
11. `django-filter` provides advanced field-specific filtering.
12. We can use searching, ordering, filtering and pagination together in the same generic view.

## 9. Practice Exercise

Create an API using `MyPaginationModel` and `MyPaginationModelSerializer`.

Implement the following features:

1. Search records using the `name` and `description` fields.
2. Allow ordering using `name` and `description`.
3. Support ascending and descending ordering.
4. Filter records by `name` using `django-filter`.
5. Add pagination to the same API.

Try these API URLs:

```text
# Search
?search=Shiv

# Ascending order
?ordering=name

# Descending order
?ordering=-name

# Search and ordering together
?search=Shiv&ordering=-name

# Filter by name
?name=Shiv

# Pagination
?page=2
```

**Expected result:** A single API endpoint should support searching, filtering, ordering and pagination.
