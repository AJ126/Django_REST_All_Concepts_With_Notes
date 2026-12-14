# Authentication and Authorization in Django REST Framework (DRF)

# 1. Authentication

**Authentication is the process of verifying the identity of a user.**

In simple words, authentication checks who the user is.

We can perform authentication using different methods, such as:

- Username and password.
- Authentication tokens.
- Session IDs.
- JSON Web Tokens (JWT).

### Types of Authentication in DRF

Django REST Framework provides several built-in authentication classes:

1. Basic Authentication
2. Session Authentication
3. Token Authentication

JWT Authentication can be implemented using a third-party package such as SimpleJWT.

We can also implement our own custom authentication mechanism.

# 2. Authorization

**Authorization is the process of checking whether an authenticated user has permission to access a particular resource or perform a particular operation.**

In simple words, authorization checks what the user is allowed to do.

For example:

Suppose we have a Customer Management System.

- Shiv logs in successfully. This is authentication.
- Shiv can view customer records but cannot delete them. This is authorization.

### Difference Between Authentication and Authorization

| Authentication | Authorization |
|---|---|
| Verifies the identity of a user. | Checks the user's access permissions. |
| Checks who the user is. | Checks what the user can do. |
| Usually happens before authorization. | Usually happens after authentication. |
| Example: Username and password. | Example: Admin can delete records. |

**Remember:**

Authentication = Who are you?

Authorization = What are you allowed to do?

# 3. Token-Based Authentication

Token Authentication is an authentication mechanism in which the client sends a token with every protected API request.

The server validates the token and identifies the corresponding user.

Token Authentication is commonly suitable for native mobile and desktop clients.

### How does Token Authentication work?

1. The user provides their username and password.
2. The server verifies the credentials.
3. The server generates an authentication token.
4. The client stores the token.
5. The client sends the token with every protected API request.
6. The server validates the token and allows or denies access.

### Steps to Implement Token Authentication

DRF provides Token Authentication through the `rest_framework.authtoken` application.

**Step 1: Add authtoken to INSTALLED_APPS**

Open `settings.py` and add:

```python
INSTALLED_APPS = [
    # Django REST Framework
    "rest_framework",

    # Token Authentication
    "rest_framework.authtoken",
]
```

**Step 2: Run migrations**

Execute:

```bash
python manage.py migrate
```

This creates the required database table for storing authentication tokens.

The default database table name is:

```text
authtoken_token
```

**Step 3: Generate tokens**

We can generate tokens in two ways:

- From the Django admin interface by selecting a user and creating a token.
- Through the token authentication endpoint.

**Step 4: Configure the token endpoint**

Add the following code in `urls.py`:

```python
from django.urls import path
from rest_framework.authtoken import views as auth_views

urlpatterns = [
    path(
        'api-token-auth/',
        auth_views.obtain_auth_token,
        name='api_token_auth'
    ),
]
```

**Step 5: Generate a token using the API**

Send a POST request to:

```text
http://127.0.0.1:8000/api-token-auth/
```

Request body:

```json
{
    "username": "your_username",
    "password": "your_password"
}
```

If the credentials are valid, the response contains a token:

```json
{
    "token": "your_generated_token"
}
```

**Step 6: Send the token with API requests**

For protected endpoints, add this header:

```text
Authorization: Token your_generated_token
```

The server uses this token to identify the user.

**Important:** Token Authentication must be used over HTTPS in production to protect credentials and tokens during transmission.

# 4. Authentication and Authorization on a Particular View

Our application may contain several view classes.

If we want to enable authentication and authorization for only a particular view, we can use the local configuration approach.

### Example

**views.py**

```python
from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from app_007_mixins.models import MyModel
from app_007_mixins.serializers import MyModelSerializer


class MyAuthViewSet(viewsets.ModelViewSet):

    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer

    # Authentication configuration
    authentication_classes = [TokenAuthentication]

    # Permission configuration
    permission_classes = [IsAuthenticated]
```

### Explanation

- `authentication_classes`: Defines how DRF should authenticate the incoming request.
- `TokenAuthentication`: Authenticates the user using a token.
- `permission_classes`: Defines which users are allowed to access the endpoint.
- `IsAuthenticated`: Allows only authenticated users.

Now, to access this protected endpoint, the client must send a valid authentication token.

Without valid authentication, the request will be rejected.

Depending on the authentication scheme and request, DRF can return `401 Unauthorized` or `403 Forbidden`.

# 5. Authentication and Authorization on All Views Globally

If we want to enable authentication and authorization for all API views, we can configure them globally.

Add the following configuration inside `settings.py`:

```python
REST_FRAMEWORK = {

    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],

    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
}
```

### Explanation

- `DEFAULT_AUTHENTICATION_CLASSES`: Defines the default authentication mechanism for all API views.
- `DEFAULT_PERMISSION_CLASSES`: Defines the default permission rules for all API views.

Now, all API views will require authenticated users by default.

If a particular view needs different permissions, we can override the global configuration locally.

# 6. Permission Classes in DRF

Django REST Framework provides several built-in permission classes.

Common permission classes are:

1. `AllowAny`
2. `IsAuthenticated`
3. `IsAdminUser`
4. `IsAuthenticatedOrReadOnly`
5. `DjangoModelPermissions`
6. `DjangoModelPermissionsOrAnonReadOnly`

Let's understand each one.

## 6.1 AllowAny Permission Class

`AllowAny` allows unrestricted access to an API endpoint.

It allows both authenticated and unauthenticated users to access the endpoint.

It is useful when we want to make a particular API publicly accessible.

**Example:**

```python
from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import AllowAny


class TestPermissionView(viewsets.ModelViewSet):

    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer

    authentication_classes = [TokenAuthentication]
    permission_classes = [AllowAny]
```

Now, authentication is not required to pass the permission check for this endpoint.

**Important points:**

- `AllowAny` allows unrestricted access.
- It can be used to override globally configured permissions.
- It is also DRF's default permission policy when no other default permission class is configured.

Note: If a client sends invalid credentials, authentication can still fail even when the permission class is `AllowAny`.

## 6.2 IsAuthenticated Permission Class

`IsAuthenticated` allows only authenticated users to access an API endpoint.

Unauthenticated users are denied access.

**Example:**

```python
from rest_framework.permissions import IsAuthenticated

permission_classes = [IsAuthenticated]
```

**Use case:**

If we want our API to be accessible only by registered and authenticated users, we should use `IsAuthenticated`.

## 6.3 IsAdminUser Permission Class

`IsAdminUser` allows only admin users to access an API endpoint.

DRF checks the Django user's `is_staff` property.

If `is_staff` is `True`, the user passes this permission check.

If `is_staff` is `False`, access is denied.

**Example:**

```python
from rest_framework.permissions import IsAdminUser

permission_classes = [IsAdminUser]
```

**Use case:**

It is useful when we want an API to be accessible only by staff users.

**Important:** `IsAdminUser` checks `is_staff`, not `is_superuser`. A staff user does not necessarily have superuser privileges.

## 6.4 IsAuthenticatedOrReadOnly Permission Class

`IsAuthenticatedOrReadOnly` allows everyone to perform read operations, but only authenticated users can perform write operations.

### Read-only methods

- GET
- HEAD
- OPTIONS

These are called safe methods.

### Write methods

- POST
- PUT
- PATCH
- DELETE

These operations require authentication.

**Example:**

```python
from rest_framework.permissions import IsAuthenticatedOrReadOnly

permission_classes = [IsAuthenticatedOrReadOnly]
```

**Use case:**

If everyone should be able to view records but only registered users should be able to create, update or delete records, use this permission class.

## 6.5 DjangoModelPermissions

`DjangoModelPermissions` checks whether an authenticated user has the required Django model permissions.

It connects API authorization with Django's built-in permission system.

For example, Django provides model permissions for:

- Add
- Change
- Delete
- View

### Default permission mapping

| HTTP method | Required model permission |
|---|---|
| POST | `add` |
| PUT | `change` |
| PATCH | `change` |
| DELETE | `delete` |
| GET | No model permission by default |

**Important:** DRF's default `DjangoModelPermissions` mapping does not require the `view` permission for GET requests. It can be customized by overriding `perms_map`.

### How to provide model permissions?

We can assign model permissions to users or groups using the Django admin interface.

For example:

- To create a record, the user needs the `add` permission.
- To update a record, the user needs the `change` permission.
- To delete a record, the user needs the `delete` permission.

**Example:**

```python
from rest_framework.permissions import DjangoModelPermissions

permission_classes = [DjangoModelPermissions]
```

The user must be authenticated and have the required model permission for the requested operation.

## 6.6 DjangoModelPermissionsOrAnonReadOnly

`DjangoModelPermissionsOrAnonReadOnly` works similarly to `DjangoModelPermissions`.

The main difference is that it allows unauthenticated users to access read-only endpoints.

Authenticated users must have the required model permissions for protected operations.

**Example:**

```python
from rest_framework.permissions import DjangoModelPermissionsOrAnonReadOnly

permission_classes = [DjangoModelPermissionsOrAnonReadOnly]
```

**Use case:**

It is useful when everyone should be able to read data, but only authenticated users with the required model permissions should be allowed to perform write operations.

# 7. Custom Permissions

DRF provides built-in permission classes, but sometimes our application requires custom permission rules.

In that situation, we can create our own permission class.

To create a custom permission:

1. Create a class that inherits from `BasePermission`.
2. Override the `has_permission()` method.
3. Return `True` if access is allowed.
4. Return `False` if access is denied.

### Example: Allow only read operations

Create a file named `permissions.py`.

**permissions.py**

```python
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsReadOnly(BasePermission):

    def has_permission(self, request, view):

        if request.method in SAFE_METHODS:
            return True

        return False
```

### Explanation

- `BasePermission`: Base class for creating custom permissions.
- `SAFE_METHODS`: Contains GET, HEAD and OPTIONS.
- `has_permission()`: Checks whether the request is allowed.
- `True`: Allows the request.
- `False`: Denies the request.

### Use the custom permission in a ViewSet

**views.py**

```python
from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication

from app_008_auth.permissions import IsReadOnly


class MyReadOnlyViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsReadOnly]
```

**Important:** `ReadOnlyModelViewSet` already provides only read operations. In this example, `IsReadOnly` demonstrates how to use a custom permission class. If you need to allow read operations and restrict write operations on a normal `ModelViewSet`, use `viewsets.ModelViewSet` with this permission class.

# 8. Limitation of Token Authentication

In Token Authentication, tokens are stored in the database.

For every authenticated request:

1. DRF receives the token.
2. DRF checks the token in the database.
3. DRF identifies the associated user.
4. DRF continues with permission checking.

This requires a database lookup for token validation on authenticated requests.

For applications with a large number of requests, this can add database load.

One alternative is JWT Authentication.

JWT Authentication allows the server to validate a signed token without looking up a stored token record in the database on every request.

However, JWT does not eliminate all database access. The application may still need database queries for permissions, user data and other business operations.

# 9. JWT (JSON Web Token) Authentication

JWT stands for **JSON Web Token**.

Django REST Framework does not include JWT authentication as a built-in authentication class.

We can implement JWT Authentication using third-party packages.

One commonly used package is:

**Django REST Framework Simple JWT**

### Step 1: Install SimpleJWT

Run the following command:

```bash
pip install djangorestframework-simplejwt
```

### Step 2: Configure JWT Authentication in settings.py

Add the following configuration:

```python
REST_FRAMEWORK = {

    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],

    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
}
```

### Step 3: Configure JWT URLs

Open `urls.py` and add the following URL patterns:

```python
from django.urls import path

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView
)

urlpatterns = [

    # Generate access and refresh tokens
    path(
        'api/token/',
        TokenObtainPairView.as_view(),
        name='token_obtain_pair'
    ),

    # Generate a new access token
    path(
        'api/token/refresh/',
        TokenRefreshView.as_view(),
        name='token_refresh'
    ),

    # Verify a token
    path(
        'api/token/verify/',
        TokenVerifyView.as_view(),
        name='token_verify'
    ),
]
```

### Step 4: Generate JWT Tokens

Send a POST request to:

```text
http://127.0.0.1:8000/api/token/
```

Request body:

```json
{
    "username": "your_username",
    "password": "your_password"
}
```

If the credentials are valid, the response will contain two tokens:

```json
{
    "refresh": "your_refresh_token",
    "access": "your_access_token"
}
```

The access token is used to access protected API endpoints.

The refresh token is used to obtain a new access token.

# 10. How JWT Works

JWT authentication commonly involves three important concepts:

1. Access Token
2. Refresh Token
3. Verify Token

## 10.1 Access Token

An access token is used to access protected API endpoints.

The client sends this token in the Authorization header with each protected request.

The default access token expiration time in SimpleJWT is 5 minutes.

This expiration time can be customized.

### Configure token expiration

Add the following configuration in `settings.py`:

```python
from datetime import timedelta

SIMPLE_JWT = {

    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=30),

    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
}
```

Now:

- Access token expires after 30 minutes.
- Refresh token expires after 1 day.

## 10.2 Refresh Token

A refresh token is used to obtain a new access token without asking the user to enter their username and password again.

When the access token expires:

1. The client sends the refresh token to the refresh endpoint.
2. SimpleJWT validates the refresh token.
3. If it is valid and not expired, a new access token is generated.
4. The client uses the new access token for subsequent API requests.

**Refresh endpoint:**

```text
http://127.0.0.1:8000/api/token/refresh/
```

Request body:

```json
{
    "refresh": "your_refresh_token"
}
```

Response:

```json
{
    "access": "new_access_token"
}
```

The default refresh token lifetime is 1 day.

It can be customized using `REFRESH_TOKEN_LIFETIME` in `SIMPLE_JWT`.

Once the refresh token expires, the user generally needs to authenticate again to obtain a new token pair.

**Important:** SimpleJWT does not require a `JWT_ALLOW_REFRESH = True` setting. The refresh endpoint is provided through `TokenRefreshView`.

## 10.3 Verify Token

The token verification endpoint checks whether a JWT is valid.

**Verify endpoint:**

```text
http://127.0.0.1:8000/api/token/verify/
```

Send a POST request with the token:

```json
{
    "token": "your_access_or_refresh_token"
}
```

If the token is valid, the endpoint returns a successful response.

If the token is invalid or expired, it returns an error response.

**Important:** Token verification checks token validity. It does not guarantee that the user still has permission to access a particular resource.

# 11. JWT Authentication in a View Class

We can also configure JWT authentication locally for a particular view class.

### Example

**views.py**

```python
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication


class MyJWTAuthViewSet(viewsets.ModelViewSet):

    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
```

Now this ViewSet requires a valid JWT access token.

### How to send JWT token?

Add the following header to the API request:

```text
Authorization: Bearer your_access_token
```

**Important:** SimpleJWT uses `Bearer` as the default authorization header prefix.

We can customize it using `SIMPLE_JWT` in `settings.py`.

```python
SIMPLE_JWT = {
    'AUTH_HEADER_TYPES': ('Bearer',),
}
```

For example, if we configure:

```python
SIMPLE_JWT = {
    'AUTH_HEADER_TYPES': ('JWT',),
}
```

Then the client must send:

```text
Authorization: JWT your_access_token
```

# 12. Custom Authentication

Sometimes our application requires a custom authentication mechanism.

In that situation, we can create our own authentication class.

### Steps to create custom authentication

1. Create a class that inherits from `BaseAuthentication`.
2. Override the `authenticate()` method.
3. Validate the supplied credentials.
4. Return `(user, auth)` when authentication succeeds.
5. Raise `AuthenticationFailed` when supplied credentials are invalid.

If the authentication class does not find credentials that it handles, it can return `None` so another configured authentication class can try.

### Example

Create a file named `authentications.py`.

**authentications.py**

```python
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from django.contrib.auth.models import User


class CustomAuthentication(BaseAuthentication):

    def authenticate(self, request):

        username = request.query_params.get('username')

        if username is None:
            return None

        try:
            user = User.objects.get(username=username)

        except User.DoesNotExist:
            raise AuthenticationFailed('Invalid username')

        return (user, None)
```

**Important security warning:** This example only finds a user by username. It does not verify a password, token or other secret. Anyone who knows a username could impersonate that user. It is only an illustration of the authentication class structure and must never be used as real authentication in a production application.

A real custom authentication class must verify a secure credential, such as a token or signed request.

### Use custom authentication in a ViewSet

**views.py**

```python
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from app_008_auth.authentications import CustomAuthentication


class MyCustomAuthViewSet(viewsets.ModelViewSet):

    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer

    authentication_classes = [CustomAuthentication]
    permission_classes = [IsAuthenticated]
```

# 13. Basic Authentication

Basic Authentication is one of the simplest authentication mechanisms in DRF.

It sends the username and password with every request through the Authorization header.

The credentials are encoded using Base64.

### Example

Suppose the username is:

```text
shiv
```

And the password is:

```text
password123
```

The client encodes the username and password in this format:

```text
username:password
```

It then sends the encoded value using the Authorization header:

```text
Authorization: Basic base64_encoded_credentials
```

### Important points

- Basic Authentication is easy to configure.
- Username and password are sent with every request.
- Base64 is encoding, not encryption.
- Anyone who intercepts the credentials can decode them.
- HTTPS is essential to protect credentials during transmission.

Basic Authentication can be useful for testing, but sending the user's password with every request makes it less suitable for many production API designs.

# 14. Session Authentication

Session Authentication is the traditional authentication mechanism used in Django web applications.

DRF provides Session Authentication through:

```python
rest_framework.authentication.SessionAuthentication
```

It uses Django's built-in authentication and session framework.

### How does Session Authentication work?

1. The user logs in using their username and password.
2. Django verifies the credentials.
3. Django creates a session for the user.
4. The browser stores the session ID in a cookie.
5. The browser sends the session cookie with subsequent requests.
6. Django uses the session to identify the authenticated user.

### Important points

- Session Authentication uses Django's session framework.
- It is commonly used when the frontend and backend work together using browser sessions.
- It is suitable for traditional Django applications.
- CSRF protection is important for unsafe methods such as POST, PUT, PATCH and DELETE.

When using DRF's `SessionAuthentication`, authenticated requests using unsafe methods must include a valid CSRF token.

# 15. Summary of Authentication Methods

| Authentication type | How it works | Common use |
|---|---|---|
| Basic Authentication | Sends Base64-encoded username and password. | Testing and simple integrations over HTTPS |
| Session Authentication | Uses Django session cookies. | Browser-based applications |
| Token Authentication | Uses a database-backed token. | Mobile and desktop clients |
| JWT Authentication | Uses signed access and refresh tokens. | APIs used by web and mobile applications |
| Custom Authentication | Uses application-specific credential validation. | Special authentication requirements |

# 16. Summary of Permission Classes

| Permission class | Access |
|---|---|
| `AllowAny` | Everyone can access. |
| `IsAuthenticated` | Only authenticated users can access. |
| `IsAdminUser` | Only users with `is_staff=True` can access. |
| `IsAuthenticatedOrReadOnly` | Everyone can read; authenticated users can write. |
| `DjangoModelPermissions` | Authenticated users need the required model permissions. |
| `DjangoModelPermissionsOrAnonReadOnly` | Everyone can read; authenticated users need model permissions for protected write operations. |
| Custom Permission | Access depends on our own permission logic. |

# 17. Final Understanding

Authentication and authorization are important parts of API security.

Remember:

- Authentication verifies the identity of a user.
- Authorization checks what the user is allowed to do.
- Authentication classes identify users.
- Permission classes decide whether users can access an endpoint.
- Token Authentication stores tokens in the database.
- JWT Authentication uses signed tokens.
- Access tokens are used to access protected endpoints.
- Refresh tokens are used to obtain new access tokens.
- Custom authentication can be created using `BaseAuthentication`.
- Custom permissions can be created using `BasePermission`.

**Important:** Authentication and authorization are separate concepts. A user may be successfully authenticated but still not have permission to perform a particular operation.
