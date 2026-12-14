# Error Handling in Django

## 6. Error Handling in Django

When we develop APIs, we should handle errors properly.

We should not expose unnecessary internal Django errors or technical details to partner applications.

For example, suppose a partner application requests a customer record that does not exist.

Instead of returning an uncontrolled server error, we should return an appropriate error response.

### Example using a Django class-based view and custom SerializeMixin

```python
import json

from django.http import HttpResponse
from django.views import View

class ShowInfoTestListWithMixin(SerializeMixin, View):

    def get(self, request, *args, **kwargs):

        pk = kwargs.get('pk')

        try:
            data = testInfo.objects.get(id=pk)

        except testInfo.DoesNotExist:

            json_data = json.dumps({
                'msg': 'Specified Record Not Found'
            })

            return HttpResponse(
                json_data,
                content_type='application/json',
                status=404
            )

        else:

            json_data = self.serialize_data(data)

            return HttpResponse(
                json_data,
                content_type='application/json'
            )
```

**Explanation:**

- `SerializeMixin` is a custom mixin that provides the `serialize_data()` method.
- `testInfo.objects.get(id=pk)` retrieves the requested record.
- If the record does not exist, Django raises `testInfo.DoesNotExist`.
- The `except` block handles the error.
- We return a meaningful error message with HTTP status code `404`.
- If the record exists, the `else` block serializes the data and returns it.

**Note:** This example uses a normal Django class-based view (`View`) and a custom mixin. It is not an example of a built-in DRF mixin.

### Setting HTTP status codes in HttpResponse

We can explicitly set an HTTP status code using the `status` parameter.

Example:

```python
return HttpResponse(
    json_data,
    content_type='application/json',
    status=403
)
```

Common HTTP status codes:

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

---
