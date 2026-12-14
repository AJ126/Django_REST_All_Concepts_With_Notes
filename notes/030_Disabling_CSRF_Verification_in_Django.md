# Disabling CSRF Verification in Django

## 8. Disable CSRF Verification in Django

CSRF stands for **Cross-Site Request Forgery**.

Django provides CSRF protection to help prevent unauthorized requests made through a user's authenticated browser session.

Sometimes, during API testing, we may need to disable CSRF verification for a particular view.

There are different ways to disable CSRF verification.

**Important:** Disabling CSRF protection should only be done when necessary. Do not disable it casually in production.

### 8.1 Disable CSRF using @csrf_exempt decorator

We can use the `@csrf_exempt` decorator to disable CSRF verification for a particular function-based view.

**Example:**

```python
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def my_view(request):
    # View logic
    pass
```

### 8.2 Disable CSRF for a class-based view

For class-based views, we can use `method_decorator`.

**Example:**

```python
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

@method_decorator(csrf_exempt, name='dispatch')
class EmployeeListCBV(View):

    def get(self, request, *args, **kwargs):
        # GET logic
        pass

    def post(self, request, *args, **kwargs):
        # POST logic
        pass
```

**Explanation:**

- `method_decorator` allows us to apply a function-based decorator to a class-based view method.
- `name='dispatch'` applies the decorator to the class's `dispatch()` method.
- `@csrf_exempt` disables CSRF verification for requests handled by that view.

### 8.3 Disable CSRF through settings.py

We can also disable CSRF middleware at the project level by commenting out the following middleware in `settings.py`:

```python
'django.middleware.csrf.CsrfViewMiddleware',
```

**Important warning:**

This disables Django's CSRF middleware project-wide. It is strongly discouraged for production applications, especially applications using session-based authentication.

In Django REST Framework, CSRF requirements also depend on the authentication method. For example, `SessionAuthentication` enforces CSRF validation for authenticated requests.

---
