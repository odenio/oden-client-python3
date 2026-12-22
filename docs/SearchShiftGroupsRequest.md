# SearchShiftGroupsRequest

Shift group search. Supply `id`, `line`, or `factory`; `name` narrows the result. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**line** | [**Line**](Line.md) |  | [optional] 
**factory** | [**Factory**](Factory.md) |  | [optional] 
**name** | **str** |  | [optional] 

## Example

```python
from oden.models.search_shift_groups_request import SearchShiftGroupsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchShiftGroupsRequest from a JSON string
search_shift_groups_request_instance = SearchShiftGroupsRequest.from_json(json)
# print the JSON string representation of the object
print(SearchShiftGroupsRequest.to_json())

# convert the object into a dict
search_shift_groups_request_dict = search_shift_groups_request_instance.to_dict()
# create an instance of SearchShiftGroupsRequest from a dict
search_shift_groups_request_from_dict = SearchShiftGroupsRequest.from_dict(search_shift_groups_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


