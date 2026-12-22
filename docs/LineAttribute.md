# LineAttribute

One value of one attribute type, set on a line.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attribute_type** | [**AttributeType**](AttributeType.md) |  | 
**value** | **str** |  | 
**created_at** | **datetime** | When the value was set on the line. | [optional] [readonly] 

## Example

```python
from oden.models.line_attribute import LineAttribute

# TODO update the JSON string below
json = "{}"
# create an instance of LineAttribute from a JSON string
line_attribute_instance = LineAttribute.from_json(json)
# print the JSON string representation of the object
print(LineAttribute.to_json())

# convert the object into a dict
line_attribute_dict = line_attribute_instance.to_dict()
# create an instance of LineAttribute from a dict
line_attribute_from_dict = LineAttribute.from_dict(line_attribute_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


