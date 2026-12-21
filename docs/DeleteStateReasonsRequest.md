# DeleteStateReasonsRequest

Remove the reason `name` under `category` from every line in `lines`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**lines** | [**List[Line]**](Line.md) |  | 
**category** | [**StateCategory**](StateCategory.md) |  | 
**name** | **str** |  | 

## Example

```python
from oden.models.delete_state_reasons_request import DeleteStateReasonsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteStateReasonsRequest from a JSON string
delete_state_reasons_request_instance = DeleteStateReasonsRequest.from_json(json)
# print the JSON string representation of the object
print(DeleteStateReasonsRequest.to_json())

# convert the object into a dict
delete_state_reasons_request_dict = delete_state_reasons_request_instance.to_dict()
# create an instance of DeleteStateReasonsRequest from a dict
delete_state_reasons_request_from_dict = DeleteStateReasonsRequest.from_dict(delete_state_reasons_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


