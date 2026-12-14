# Django – Important Points

## 1. Django Decorators

Decorators are used to modify or extend the behavior of functions and methods without changing their original code.

Django provides several built-in decorators for different purposes.

### 1.1 @admin.register()

This decorator is used to register a Django model with the Django Admin site.

Instead of using `admin.site.register()`, we can use this decorator.

**admin.py**

```python
from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = ['id', 'name', 'email']
```

**Alternative approach:**

```python
from django.contrib import admin
from .models import Student


class StudentAdmin(admin.ModelAdmin):

    list_display = ['id', 'name', 'email']


admin.site.register(Student, StudentAdmin)
```

Both approaches register the Student model in the Django Admin panel.

### 1.2 @csrf_exempt

CSRF stands for Cross-Site Request Forgery.

Django provides CSRF protection to prevent unauthorized requests from malicious websites.

The `@csrf_exempt` decorator disables CSRF protection for a particular view.

**views.py**

```python
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse


@csrf_exempt
def my_view(request):

    return HttpResponse("CSRF protection is disabled for this view")
```

**Important:**

- `@csrf_exempt` does not generate or provide a CSRF token.
- It tells Django not to perform CSRF validation for that view.
- We should avoid using it unnecessarily because it reduces CSRF protection.

For normal Django forms, use CSRF protection instead:

```html
<form method="POST">

    {% csrf_token %}

    <input type="text" name="name">

    <button type="submit">Submit</button>

</form>
```

### 1.3 @method_decorator

Sometimes we need to apply a function-based decorator to a class-based view.

For this purpose, Django provides `method_decorator`.

Import:

```python
from django.utils.decorators import method_decorator
```

**Example:**

```python
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse


@method_decorator(csrf_exempt, name='dispatch')
class MyView(View):

    def post(self, request):

        return HttpResponse("POST request received")
```

Here:

- `csrf_exempt` is a function-based decorator.
- `method_decorator` applies it to the class-based view.
- `dispatch` handles incoming HTTP methods and routes requests to the appropriate method.

**Important:** This example disables CSRF protection for the class-based view. Use it only when there is a specific security reason.

---

## 2. Sending HTTP Requests from the Command Prompt

Normally, we send HTTP requests using a web browser or API testing tools.

But we can also send HTTP requests directly from the command prompt or terminal.

For this purpose, we can use command-line HTTP clients.

Two popular command-line HTTP clients are:

1. cURL
2. HTTPie

### 2.1 cURL

cURL is a command-line tool used to transfer data between a client and a server using different network protocols, including HTTP and HTTPS.

It is commonly used to test APIs.

**Example – GET request**

```bash
curl http://127.0.0.1:8000/
```

**Example – POST request**

```bash
curl -X POST http://127.0.0.1:8000/api/students/ ^
-H "Content-Type: application/json" ^
-d "{\"name\":\"Shiv\",\"email\":\"shiv@example.com\"}"
```

On Windows CMD, `^` continues a command onto the next line. In PowerShell, use its appropriate line continuation or write the command on one line.

### 2.2 HTTPie

HTTPie is another command-line HTTP client.

It provides a user-friendly format for sending HTTP requests and displaying responses.

Many developers prefer HTTPie because its output is easy to read.

### Install HTTPie

```bash
python -m pip install httpie
```

### How to use HTTPie with Django

Follow these steps:

**Step 1:** Open the first command prompt and activate your Django virtual environment.

**Step 2:** Start the Django server.

```bash
python manage.py runserver
```

**Step 3:** Open another command prompt or terminal.

**Step 4:** Activate your virtual environment if HTTPie is installed inside it.

**Step 5:** Send an HTTP request.

**GET request:**

```bash
http GET http://127.0.0.1:8000/
```

**POST request:**

```bash
http POST http://127.0.0.1:8000/api/students/ name=Shiv email=shiv@example.com
```

HTTPie automatically sends JSON data when using this syntax.

**GET request with query parameters:**

```bash
http GET http://127.0.0.1:8000/api/students/ search==Shiv
```

**Important:** The Django server must be running before you send requests to its local URL.

### Difference between cURL and HTTPie

| Feature | cURL | HTTPie |
|---|---|---|
| Command-line HTTP client | Yes | Yes |
| GET and POST requests | Yes | Yes |
| JSON requests | Supported | Convenient syntax |
| Readable output | Depends on options | User-friendly by default |
| Installation | Commonly preinstalled | Usually installed separately |

---

## 3. CORS – Cross-Origin Resource Sharing

### 3.1 What is CORS?

CORS stands for Cross-Origin Resource Sharing.

It is a browser security mechanism that controls whether a frontend application can access resources from a different origin.

By default, browsers enforce a security policy called the Same-Origin Policy.

### 3.2 What problem does CORS solve?

Suppose we have two applications.

**Frontend – Angular**

```text
http://localhost:4200
```

**Backend – Django REST API**

```text
http://127.0.0.1:8000
```

These applications have different origins.

An origin consists of:

- Protocol (HTTP or HTTPS)
- Hostname
- Port

Even `localhost` and `127.0.0.1` are different hostnames.

Therefore, the browser treats these URLs as different origins.

When Angular sends an HTTP request to Django, the browser checks whether the backend allows that origin.

If the required CORS headers are missing or incorrect, the browser blocks JavaScript from accessing the response.

### 3.3 Why do we use django-cors-headers?

Django provides a third-party package called `django-cors-headers` to configure CORS behavior.

This package adds the necessary HTTP response headers so that browsers can determine whether cross-origin requests are permitted.

Think of CORS like a security gate at an office:

- Without permission, visitors are not allowed to enter.
- With permission, approved visitors can enter.

`django-cors-headers` helps Django configure this permission.

### 3.4 Important CORS response headers

Some important headers include:

**Access-Control-Allow-Origin**

Specifies which origin is allowed to access the response.

**Access-Control-Allow-Methods**

Specifies which HTTP methods are allowed.

**Access-Control-Allow-Headers**

Specifies which request headers are allowed.

These headers help the browser decide whether a cross-origin request is permitted.

---

## 4. Installing django-cors-headers

Install the package using pip.

```bash
pip install django-cors-headers
```

Alternatively:

```bash
python -m pip install django-cors-headers
```

### Step 1: Add it to INSTALLED_APPS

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

    'corsheaders',
]
```

### Step 2: Add middleware

Add `CorsMiddleware` near the beginning of the middleware list, preferably before middleware that can generate responses.

**settings.py**

```python
MIDDLEWARE = [

    'corsheaders.middleware.CorsMiddleware',

    'django.middleware.security.SecurityMiddleware',

    'django.contrib.sessions.middleware.SessionMiddleware',

    'django.middleware.common.CommonMiddleware',

    'django.middleware.csrf.CsrfViewMiddleware',

    'django.contrib.auth.middleware.AuthenticationMiddleware',

    'django.contrib.messages.middleware.MessageMiddleware',

    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
```

### Step 3: Allow all origins (Development only)

For local development, we can allow all origins:

```python
CORS_ALLOW_ALL_ORIGINS = True
```

This allows requests from any origin, subject to other browser and server security restrictions.

**Warning:** Do not use this setting carelessly in production.

### Step 4: Allow specific origins (Recommended)

For production, specify only the frontend origins that should access the backend.

**settings.py**

```python
CORS_ALLOWED_ORIGINS = [

    "http://localhost:4200",

    "https://yourfrontend.com",

]
```

Now only the listed origins are allowed by the CORS configuration.

---

## 5. CORS vs CSRF

These two concepts are different, although both are related to browser security.

| Feature | CORS | CSRF |
|---|---|---|
| Full form | Cross-Origin Resource Sharing | Cross-Site Request Forgery |
| Purpose | Controls cross-origin access | Protects against forged requests |
| Main concern | Which origins can access responses | Whether a state-changing request is legitimate |
| Django configuration | `django-cors-headers` | Django CSRF middleware and tokens |
| Common example | Angular calling Django API | Protecting a Django form submission |

**Important:** CORS does not replace CSRF protection.

If your Angular application uses cookie-based authentication, you may also need to configure Django's CSRF trusted origins and implement the appropriate CSRF token handling.

For example:

```python
CSRF_TRUSTED_ORIGINS = [

    "http://localhost:4200",

]
```

This setting is separate from `CORS_ALLOWED_ORIGINS`.

---

## 6. Important Points to Remember

1. `@admin.register()` registers a model in the Django Admin panel.
2. `@csrf_exempt` disables CSRF protection for a particular view.
3. `method_decorator` applies function-based decorators to class-based views.
4. cURL and HTTPie are command-line HTTP clients.
5. HTTPie provides convenient syntax and readable output.
6. The Django server must be running before sending requests to its local URL.
7. CORS stands for Cross-Origin Resource Sharing.
8. Browsers enforce the Same-Origin Policy.
9. `django-cors-headers` helps configure cross-origin access.
10. `CORS_ALLOW_ALL_ORIGINS = True` is suitable only for controlled development environments.
11. Use `CORS_ALLOWED_ORIGINS` to allow specific frontend origins.
12. CORS and CSRF solve different security problems.

---

## 7. Practice Exercise

Create a Django REST Framework API and connect it with an Angular frontend.

Complete the following tasks:

1. Register the Student model using `@admin.register()`.
2. Create a function-based view and understand how `@csrf_exempt` works.
3. Create a class-based view and apply a decorator using `method_decorator`.
4. Start your Django server.
5. Send GET and POST requests using HTTPie.
6. Install `django-cors-headers`.
7. Configure Angular's origin in `CORS_ALLOWED_ORIGINS`.
8. Send an HTTP request from Angular to Django and verify the response.

**Expected result:** You should understand Django decorators, command-line HTTP clients, and how to configure CORS when connecting Angular with Django REST Framework.
