# DRF – Nested Serializers

## 1. What are Nested Serializers?

Sometimes we need to use one serializer inside another serializer to display related model information.

This concept is called **Nested Serializers**.

Nested serializers are useful when our models have relationships such as:

1. One-to-One relationship.
2. One-to-Many relationship.
3. Many-to-Many relationship.

### Real-life example

Assume we have two models:

- Author
- Book

One author can write multiple books, and each book belongs to one author.

Suppose we want to display author information along with all the books written by that author.

Instead of displaying only the author's information, we also want to display the related book information.

For this requirement, we can use `BookSerializer` inside `AuthorSerializer`.

This is called a Nested Serializer.

The same concept can be applied to relationships such as Musician and Album.

---

## 2. Understanding the Model Relationship

Let's create two models: `Author` and `Book`.

**models.py**

```python
from django.db import models


class Author(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    subject = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Book(models.Model):

    title = models.CharField(max_length=100)

    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name='books_by_author'
    )

    release_date = models.DateField()

    def __str__(self):
        return self.title
```

### Explanation

In the above example:

```python
author = models.ForeignKey(
    Author,
    on_delete=models.CASCADE,
    related_name='books_by_author'
)
```

We have created a ForeignKey relationship between `Book` and `Author`.

This means:

- One author can have multiple books.
- Each book belongs to one author.
- If an author is deleted, their related books will also be deleted because we used `on_delete=models.CASCADE`.

### What is related_name?

`related_name` defines the name of the reverse relationship.

For example:

```python
related_name='books_by_author'
```

We can access all books belonging to a particular author using:

```python
author.books_by_author.all()
```

Here, `author` is an Author object.

**Important:** `related_name` is optional. If we don't provide it, Django creates a default reverse relationship name using the model name followed by `_set`.

For example, without `related_name`:

```python
author.book_set.all()
```

With `related_name`:

```python
author.books_by_author.all()
```

Using `related_name` makes reverse relationships easier to understand.

---

## 3. Creating Nested Serializers

Now we will create two serializers:

1. `BookSerializer`
2. `AuthorSerializer`

We will use `BookSerializer` inside `AuthorSerializer`.

**serializers.py**

```python
from rest_framework import serializers
from .models import Author, Book


class BookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book
        fields = '__all__'


class AuthorSerializer(serializers.ModelSerializer):

    books_by_author = BookSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Author
        fields = '__all__'
```

### Explanation

**BookSerializer**

```python
class BookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book
        fields = '__all__'
```

This serializer is responsible for converting Book model objects into JSON data and validating incoming data.

**AuthorSerializer**

```python
books_by_author = BookSerializer(
    many=True,
    read_only=True
)
```

Here, we are using `BookSerializer` inside `AuthorSerializer`.

Let's understand its properties:

- `books_by_author`: This matches the `related_name` defined in the Book model.
- `BookSerializer`: Used to serialize related book records.
- `many=True`: An author can have multiple books, so we need to serialize multiple Book objects.
- `read_only=True`: This nested field is used only for displaying related books. It does not handle creating or updating books.

**Important:** The relationship name must match the reverse relationship accessor. If the names are different, use the correct field name or specify the appropriate `source` in the serializer.

---

## 4. Creating the API View

Now we can create an API endpoint to display author information along with their books.

**views.py**

```python
from rest_framework import generics
from .models import Author
from .serializers import AuthorSerializer


class AuthorList(generics.ListCreateAPIView):

    queryset = Author.objects.all()

    serializer_class = AuthorSerializer
```

**urls.py**

```python
from django.urls import path
from . import views


urlpatterns = [

    path(
        'authors/',
        views.AuthorList.as_view(),
        name='author-list'
    ),

]
```

### API endpoint

```text
http://localhost:8000/authors/
```

### Expected JSON response

Suppose we have one author and two books in our database.

```json
[
    {
        "id": 1,
        "name": "Shiv",
        "email": "shiv@example.com",
        "subject": "Python",
        "books_by_author": [
            {
                "id": 1,
                "title": "Python Fundamentals",
                "author": 1,
                "release_date": "2026-01-10"
            },
            {
                "id": 2,
                "title": "Django REST Framework",
                "author": 1,
                "release_date": "2026-02-15"
            }
        ]
    }
]
```

Now the API returns both:

1. Author information.
2. All books related to that author.

This is the main purpose of Nested Serializers.

---

## 5. Understanding many=True and read_only=True

These two properties are important when working with nested serializers.

### many=True

Use `many=True` when the relationship returns multiple related objects.

Example:

```python
books_by_author = BookSerializer(many=True)
```

An author can have multiple books, so we use `many=True`.

### When should we use many=False?

For a relationship that returns only one related object, we do not need `many=True`.

For example, in a One-to-One relationship:

```python
profile = ProfileSerializer(read_only=True)
```

`many=False` is the default value.

### read_only=True

When we use:

```python
books_by_author = BookSerializer(
    many=True,
    read_only=True
)
```

DRF uses this field to display the related books.

It does not automatically create or update related Book records when we send POST or PUT requests to the Author API.

If we want to create or update nested objects through the same API request, we must implement custom `create()` and/or `update()` methods in the parent serializer.

---

## 6. Nested Serializers for Different Relationships

Nested serializers can be used with different Django model relationships.

| Relationship | Example | Serializer configuration |
|---|---|---|
| One-to-One | User and Profile | `ProfileSerializer()` |
| One-to-Many / ForeignKey reverse relationship | Author and Books | `BookSerializer(many=True)` |
| Many-to-Many | Student and Courses | `CourseSerializer(many=True)` |

The important point is:

- Use `many=True` when the relationship returns multiple objects.
- Use the default `many=False` when the relationship returns one object.

---

## 7. Important Points to Remember

1. Nested Serializers allow us to use one serializer inside another serializer.
2. They are useful for displaying related model information.
3. They support One-to-One, ForeignKey reverse relationships and Many-to-Many relationships.
4. `related_name` defines the reverse relationship name in Django.
5. `related_name` is optional. Django provides a default reverse accessor if it is not specified.
6. The nested serializer field must refer to the correct relationship accessor.
7. Use `many=True` when multiple related objects are returned.
8. `read_only=True` allows us to display related objects without handling nested writes.
9. Nested creation and updating require custom serializer logic.
10. Nested serializers can make API responses easier for frontend applications to consume.

---

## 8. Performance Tip – select_related and prefetch_related

When an API returns multiple authors and their related books, Django may execute additional database queries to retrieve related data.

We can improve database performance using:

- `select_related()` for ForeignKey and OneToOne relationships.
- `prefetch_related()` for reverse ForeignKey and ManyToMany relationships.

For our Author and Book example, we can use:

```python
class AuthorList(generics.ListCreateAPIView):

    queryset = Author.objects.prefetch_related(
        'books_by_author'
    )

    serializer_class = AuthorSerializer
```

This helps reduce unnecessary database queries when retrieving authors and their related books.

---

## 9. Practice Exercise

Create two models:

**Author**
- name
- email
- subject

**Book**
- title
- author (ForeignKey)
- release_date

Now implement the following:

1. Create `BookSerializer`.
2. Create `AuthorSerializer`.
3. Display all related books inside the author API response.
4. Create an API endpoint to list all authors.
5. Create multiple books for the same author and verify that all books appear in the response.

**Expected result:** When we call the Author API, it should return author details along with all books written by that author.
