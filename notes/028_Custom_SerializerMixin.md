# Custom SerializerMixin

## 5. Custom SerializerMixin

Apart from the built-in DRF mixins, we can also create our own custom mixins.

A custom mixin is useful when we want to reuse common functionality across multiple serializers or views.

### Example

Suppose we have multiple serializers, such as:

- CustomerSerializer
- ProductSerializer
- EmployeeSerializer

If all these serializers need the same functionality to convert a name into uppercase, we can write that functionality once in a custom mixin.

**Step 1: Create a custom mixin**

```python
class CommonSerializerMixin:

    def format_name(self, obj):
        return obj.name.upper()
```

**Step 2: Use the custom mixin in CustomerSerializer**

```python
from rest_framework import serializers
from .models import Customer

class CustomerSerializer(
    CommonSerializerMixin,
    serializers.ModelSerializer
):

    display_name = serializers.SerializerMethodField()

    class Meta:
        model = Customer
        fields = '__all__'

    def get_display_name(self, obj):
        return self.format_name(obj)
```

**Explanation:**

- `CommonSerializerMixin` contains reusable functionality.
- `format_name()` converts the customer's name into uppercase.
- `CustomerSerializer` inherits from both `CommonSerializerMixin` and `ModelSerializer`.
- `SerializerMethodField()` allows us to add a custom field to the serializer output.
- `get_display_name()` calls the reusable `format_name()` method.

We can also reuse `CommonSerializerMixin` in other serializers.

### Difference between Serializer, ModelSerializer, Mixin, and SerializerMixin

| Name | Description |
|---|---|
| Serializer | Used to convert complex data into Python-compatible data and validate incoming data. |
| ModelSerializer | A serializer that automatically provides fields and common functionality based on a Django model. |
| Mixin | A reusable class that provides specific functionality to another class. |
| SerializerMixin | A custom mixin created by us to share common serializer functionality. It is not a built-in DRF class. |

---
