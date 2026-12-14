# Django – Debugging Using breakpoint()

## 1. What is Debugging?

Debugging is the process of finding and fixing errors (bugs) in our application.

While developing Django applications, sometimes we get unexpected results or errors.

Instead of checking every line manually, we can use a debugger to understand what is happening during code execution.

Python provides a built-in function called `breakpoint()`.

It allows us to:

1. Pause code execution at a particular line.
2. Inspect variable values.
3. Execute Python statements.
4. Move through the code line by line.
5. Find the location where an error occurs.

## 2. How to Add a Debugger in Django

Python provides the built-in `breakpoint()` function.

We can add it anywhere in our Python code where we want execution to pause.

### Example

**views.py**

```python
from django.http import JsonResponse


def customer_details(request):

    name = "Shiv"

    age = 25

    breakpoint()  # Execution pauses here

    return JsonResponse({
        "name": name,
        "age": age
    })
```

### How does it work?

Follow these steps:

**Step 1:** Add `breakpoint()` inside your Django view.

**Step 2:** Start the Django development server.

```bash
python manage.py runserver
```

**Step 3:** Open the API endpoint in your browser or API testing tool.

```text
http://127.0.0.1:8000/customer/
```

**Step 4:** Django executes the view and pauses when it reaches `breakpoint()`.

**Step 5:** The terminal displays the Python debugger prompt:

```text
(Pdb)
```

Now you can execute debugger commands directly in the terminal.

**Important:** The browser or API client will wait for the view to finish. The Django server terminal is where you interact with the debugger.

---

## 3. How to Use Debugger Commands

When execution pauses at `breakpoint()`, Python's built-in debugger (PDB) provides several commands.

| Command | Description |
|---|---|
| `n` | Execute the next line without stepping into function calls |
| `s` | Step inside a function |
| `c` | Continue execution until the next breakpoint or program completion |
| `l` | Display surrounding source code |
| `p name` | Print the value of the `name` variable |
| `p age` | Print the value of the `age` variable |
| `args` | Display the current function's arguments |
| `where` | Display the current call stack location |
| `q` | Quit the debugger |

### Example: Inspect variable values

When the debugger pauses:

```text
(Pdb) p name
'Shiv'

(Pdb) p age
25
```

We can also execute Python expressions:

```text
(Pdb) age + 5
30
```

### Example: Move to the next line

```text
(Pdb) n
```

The debugger executes the current line and moves to the next line.

### Example: Continue execution

```text
(Pdb) c
```

The application continues running.

### Example: Display source code

```text
(Pdb) l
```

Displays the surrounding lines of source code.

---

## 4. Debugging Django REST Framework APIs

We can also use `breakpoint()` inside DRF views and serializers.

### Example: Debugging an APIView

**views.py**

```python
from rest_framework.views import APIView
from rest_framework.response import Response


class CustomerAPI(APIView):

    def get(self, request):

        name = "Shiv"

        age = 25

        breakpoint()

        return Response({
            "name": name,
            "age": age
        })
```

When we call the GET endpoint, execution pauses at `breakpoint()`.

We can inspect variables:

```text
(Pdb) p name
'Shiv'

(Pdb) p age
25
```

We can also inspect the request:

```text
(Pdb) p request.method
'GET'

(Pdb) p request.user
```

This is useful when debugging:

- API request data.
- Serializer validation.
- Model objects.
- Querysets.
- Authentication.
- Unexpected API responses.

---

## 5. Debugging Serializer Validation

We can also add a breakpoint inside a serializer to understand how incoming data is processed.

**serializers.py**

```python
from rest_framework import serializers


class CustomerSerializer(serializers.Serializer):

    name = serializers.CharField()

    email = serializers.EmailField()

    def validate(self, attrs):

        breakpoint()

        return attrs
```

When we send a POST request with valid data, execution pauses inside `validate()`.

We can inspect the incoming validated attributes:

```text
(Pdb) p attrs
{'name': 'Shiv', 'email': 'shiv@example.com'}
```

This helps us understand serializer validation and identify incorrect input data.

---

## 6. Debugger Commands – Quick Reference

```text
n       Next line
s       Step into function
c       Continue execution
l       List surrounding code
p x     Print variable x
args    Show function arguments
where   Show call stack
q       Quit debugger
```

Additional useful PDB commands:

| Command | Description |
|---|---|
| `h` | Display debugger help |
| `r` | Continue until the current function returns |
| `u` | Move up one level in the call stack |
| `d` | Move down one level in the call stack |
| `pp x` | Pretty-print variable x |

---

## 7. Important Points to Remember

1. `breakpoint()` is a built-in Python debugging function.
2. It pauses execution at the line where it is placed.
3. Python normally uses PDB as the default debugger.
4. The debugger prompt appears in the terminal running Django.
5. Use `p variable_name` to inspect variable values.
6. Use `n` to execute the next line.
7. Use `s` to step inside a function.
8. Use `c` to continue execution.
9. Use `where` to inspect the call stack.
10. We can use `breakpoint()` inside Django views, DRF views, serializers and other Python functions.
11. Remove or disable breakpoints before deploying the application to production.

**Note:** If you need to disable Python breakpoints temporarily, you can set the environment variable `PYTHONBREAKPOINT=0`.

---

## 8. Practice Exercise

Create a Customer API with the following code:

```python
from rest_framework.views import APIView
from rest_framework.response import Response


class CustomerAPI(APIView):

    def post(self, request):

        name = request.data.get('name')

        email = request.data.get('email')

        breakpoint()

        return Response({
            "name": name,
            "email": email
        })
```

Send a POST request with the following JSON:

```json
{
    "name": "Shiv",
    "email": "shiv@example.com"
}
```

Now perform these tasks:

1. Print the value of `name`.
2. Print the value of `email`.
3. Check the HTTP request method.
4. Move to the next line using `n`.
5. Continue execution using `c`.

**Expected result:** You should understand how to pause Django API execution, inspect request data and debug your application using Python's built-in debugger.
