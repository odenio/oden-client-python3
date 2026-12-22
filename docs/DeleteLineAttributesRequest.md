# DeleteLineAttributesRequest

Attribute values to remove from one line.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 
**attributes** | [**List[LineAttribute]**](LineAttribute.md) |  | 

## Example

```python
from oden.models.delete_line_attributes_request import DeleteLineAttributesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteLineAttributesRequest from a JSON string
delete_line_attributes_request_instance = DeleteLineAttributesRequest.from_json(json)
# print the JSON string representation of the object
print(DeleteLineAttributesRequest.to_json())

# convert the object into a dict
delete_line_attributes_request_dict = delete_line_attributes_request_instance.to_dict()
# create an instance of DeleteLineAttributesRequest from a dict
delete_line_attributes_request_from_dict = DeleteLineAttributesRequest.from_dict(delete_line_attributes_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


