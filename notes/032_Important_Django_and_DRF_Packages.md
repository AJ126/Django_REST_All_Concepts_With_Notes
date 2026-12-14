# Important Django and DRF Packages

These packages provide additional features that are useful in Django and Django REST Framework projects.

## 1. Jazzmin

**Purpose:** Changes the look and layout of Django's default admin panel.

Jazzmin provides a modern admin interface with features such as themes, menus, icons, and light/dark modes.

### Installation

```bash
pip install django-jazzmin
```

### Configuration

Add `jazzmin` before `django.contrib.admin` in `INSTALLED_APPS`.

```python
# settings.py

INSTALLED_APPS = [
    'jazzmin',

    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Third-party apps
    'rest_framework',

    # Your apps
    'myapp',
]
```

**Important:** The order matters. Jazzmin must be placed before Django's admin application.

### Optional customization

You can customize the admin title and header using `JAZZMIN_SETTINGS`.

```python
JAZZMIN_SETTINGS = {
    "site_title": "My Project Admin",
    "site_header": "My Project",
    "site_brand": "My Project",
    "welcome_sign": "Welcome to the Admin Panel",
    "copyright": "My Project",
}
```

### Result

After starting the Django server, open:

```text
http://127.0.0.1:8000/admin/
```

You will see the redesigned admin panel.

**Real-life example:** If you build a Customer Management System, Jazzmin can make the admin panel look more professional when administrators manage customer records.

---

## 2. DRF API Logger

**Purpose:** Logs API request and response information so developers can monitor and debug API activity.

It can help you inspect:
- API endpoint URLs
- HTTP methods (GET, POST, PUT, PATCH, DELETE)
- Request data
- Response data
- HTTP status codes
- API execution time

### Installation

```bash
pip install drf-api-logger
```

### Configuration

Add the application to `INSTALLED_APPS`.

```python
# settings.py

INSTALLED_APPS = [
    # Django apps
    'django.contrib.admin',
    'django.contrib.auth',

    # Third-party apps
    'rest_framework',
    'drf_api_logger',

    # Your apps
    'myapp',
]
```

Add the middleware to `MIDDLEWARE`.

```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',

    # DRF API Logger
    'drf_api_logger.middleware.api_logger_middleware.APILoggerMiddleware',
]
```

### Enable database logging

Add the following configuration to `settings.py`.

```python
DRF_API_LOGGER_DATABASE = True

DRF_API_LOGGER_EXCLUDE_KEYS = [
    "password",
    "token",
    "access",
    "refresh",
    "secret",
    "api_key",
    "client_secret",
]

DRF_API_LOGGER_MAX_REQUEST_BODY_SIZE = 32768

DRF_API_LOGGER_MAX_RESPONSE_BODY_SIZE = 65536
```

Explanation:

| Setting | Purpose |
|---|---|
| `DRF_API_LOGGER_DATABASE` | Stores API logs in the database |
| `DRF_API_LOGGER_EXCLUDE_KEYS` | Masks sensitive data |
| `DRF_API_LOGGER_MAX_REQUEST_BODY_SIZE` | Maximum request body size in bytes |
| `DRF_API_LOGGER_MAX_RESPONSE_BODY_SIZE` | Maximum response body size in bytes |

### Run migrations

```bash
python manage.py migrate
```

When database logging is enabled, API logs can be viewed through the Django admin panel.

### Real-life example

Suppose Angular sends this request to Django:

```http
POST /api/customers/
```

Request body:

```json
{
    "name": "Shiv",
    "email": "shiv@example.com",
    "password": "secret123"
}
```

The logger can record the request and response information. Sensitive fields configured for masking should appear hidden in the logs.

**Important security points:**
- Never store passwords, access tokens, refresh tokens, or API secrets as readable log data.
- Masking is not a replacement for avoiding unnecessary sensitive data logging.
- Restrict access to API logs because they may contain personal or confidential information.
- Choose appropriate body-size limits and retention policies.

---

## 3. Django Auditlog

**Purpose:** Tracks changes made to Django model records.

It helps answer questions such as:
- Who created a record?
- Who updated a record?
- What values changed?
- When was a record deleted?

### Installation

```bash
pip install django-auditlog
```

### Configuration

Add `auditlog` to `INSTALLED_APPS`.

```python
# settings.py

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',

    # Third-party apps
    'rest_framework',
    'auditlog',

    # Your apps
    'myapp',
]
```

Add Auditlog middleware if you want it to associate changes with the user making the request.

```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',

    # Auditlog middleware
    'auditlog.middleware.AuditlogMiddleware',

    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
```

### Run migrations

```bash
python manage.py migrate
```

### Register a model for audit logging

Suppose you have a Customer model.

```python
# models.py

from django.db import models
from auditlog.registry import auditlog


class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    address = models.CharField(max_length=200)

    def __str__(self):
        return self.name


# Register model for audit logging
auditlog.register(Customer)
```

Now Auditlog tracks changes to registered Customer records.

### Example

Suppose an administrator creates this customer:

```python
Customer.objects.create(
    name="Shiv",
    email="shiv@example.com",
    address="Pune"
)
```

Later, the administrator updates the address:

```python
customer = Customer.objects.get(name="Shiv")

customer.address = "Mumbai"
customer.save()
```

Auditlog can record the change:

| Field | Old value | New value |
|---|---|---|
| address | Pune | Mumbai |

It can also associate the change with the current authenticated user when the middleware is configured correctly.

### Important points

- Auditlog uses Django model signals to track changes.
- Only registered models are tracked unless you configure broader tracking.
- The middleware helps identify the user responsible for a change.
- Auditlog tracks model changes; it is not a complete API request/response logger.

---

## 4. Difference between these packages

| Package | Main purpose |
|---|---|
| Jazzmin | Changes Django Admin's appearance |
| DRF API Logger | Logs API requests and responses |
| Django Auditlog | Tracks changes to model records |

### Which package should you use?

**Example: Customer Management System**

- Use **Jazzmin** to improve the admin panel design.
- Use **DRF API Logger** to debug and monitor API requests.
- Use **Django Auditlog** to track who changed customer records.

You can use all three packages in the same Django project. They provide different features.

## 5. Quick installation commands

```bash
pip install django-jazzmin
pip install drf-api-logger
pip install django-auditlog
```

After configuring the required applications and middleware:

```bash
python manage.py migrate
python manage.py runserver
```

## 6. Official documentation

- Jazzmin: https://django-jazzmin.readthedocs.io/
- DRF API Logger: https://drf-api-logger.readthedocs.io/
- Django Auditlog: https://django-auditlog.readthedocs.io/
