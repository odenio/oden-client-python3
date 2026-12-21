# SearchDevicesRequest

Filters for a device search. Omit all to list every device you can read.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**factory** | [**Factory**](Factory.md) |  | [optional] 
**display_name** | **str** |  | [optional] 

## Example

```python
from oden.models.search_devices_request import SearchDevicesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchDevicesRequest from a JSON string
search_devices_request_instance = SearchDevicesRequest.from_json(json)
# print the JSON string representation of the object
print(SearchDevicesRequest.to_json())

# convert the object into a dict
search_devices_request_dict = search_devices_request_instance.to_dict()
# create an instance of SearchDevicesRequest from a dict
search_devices_request_from_dict = SearchDevicesRequest.from_dict(search_devices_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


