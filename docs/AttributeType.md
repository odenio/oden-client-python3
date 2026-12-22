# AttributeType

A line attribute type of your organization: a name plus the values it allows (for example \"Process Type\" with values \"Extrusion\" and \"Molding\"). Wherever a request references an attribute type, identify it by `id` or exact `name`; `id` wins when both are sent. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** |  | [optional] 
**values** | **List[str]** | The values the type allows. On &#x60;set_attribute_type&#x60;, the complete new list. | [optional] 
**created_at** | **datetime** |  | [optional] [readonly] 
**updated_at** | **datetime** |  | [optional] [readonly] 

## Example

```python
from oden.models.attribute_type import AttributeType

# TODO update the JSON string below
json = "{}"
# create an instance of AttributeType from a JSON string
attribute_type_instance = AttributeType.from_json(json)
# print the JSON string representation of the object
print(AttributeType.to_json())

# convert the object into a dict
attribute_type_dict = attribute_type_instance.to_dict()
# create an instance of AttributeType from a dict
attribute_type_from_dict = AttributeType.from_dict(attribute_type_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


