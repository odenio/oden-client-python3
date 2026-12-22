# DeleteShiftGroupRequest

Identifies the shift group to delete.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 

## Example

```python
from oden.models.delete_shift_group_request import DeleteShiftGroupRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteShiftGroupRequest from a JSON string
delete_shift_group_request_instance = DeleteShiftGroupRequest.from_json(json)
# print the JSON string representation of the object
print(DeleteShiftGroupRequest.to_json())

# convert the object into a dict
delete_shift_group_request_dict = delete_shift_group_request_instance.to_dict()
# create an instance of DeleteShiftGroupRequest from a dict
delete_shift_group_request_from_dict = DeleteShiftGroupRequest.from_dict(delete_shift_group_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


