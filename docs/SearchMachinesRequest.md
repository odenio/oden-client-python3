# SearchMachinesRequest

Filters for a machine search. `line` is required.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 
**id** | **UUID** |  | [optional] 
**name** | **str** |  | [optional] 

## Example

```python
from oden.models.search_machines_request import SearchMachinesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchMachinesRequest from a JSON string
search_machines_request_instance = SearchMachinesRequest.from_json(json)
# print the JSON string representation of the object
print(SearchMachinesRequest.to_json())

# convert the object into a dict
search_machines_request_dict = search_machines_request_instance.to_dict()
# create an instance of SearchMachinesRequest from a dict
search_machines_request_from_dict = SearchMachinesRequest.from_dict(search_machines_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


