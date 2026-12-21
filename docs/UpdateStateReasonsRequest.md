# UpdateStateReasonsRequest

Change the existing reason `name` under `category` on every line in `lines`. At least one of `new_name` and `active` is required. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**lines** | [**List[Line]**](Line.md) |  | 
**category** | [**StateCategory**](StateCategory.md) |  | 
**name** | **str** | The reason&#39;s current name. | 
**new_name** | **str** | Rename the reason to this. | [optional] 
**active** | **bool** | Activate (true) or deactivate (false) the reason. Omit to keep each line&#39;s current value. | [optional] 

## Example

```python
from oden.models.update_state_reasons_request import UpdateStateReasonsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateStateReasonsRequest from a JSON string
update_state_reasons_request_instance = UpdateStateReasonsRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateStateReasonsRequest.to_json())

# convert the object into a dict
update_state_reasons_request_dict = update_state_reasons_request_instance.to_dict()
# create an instance of UpdateStateReasonsRequest from a dict
update_state_reasons_request_from_dict = UpdateStateReasonsRequest.from_dict(update_state_reasons_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


