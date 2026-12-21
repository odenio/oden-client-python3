# SetDeviceRequest

Create (omit `id`; `factory` and `display_name` required) or update (with `id`; omitted, empty or zero fields are preserved) a device. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**factory** | [**Factory**](Factory.md) |  | [optional] 
**display_name** | **str** |  | [optional] 
**edge_address** | **str** |  | [optional] 
**port** | **int** |  | [optional] 
**batch_size** | **int** |  | [optional] 
**customer_slug** | **str** | Create only. Defaults to the organization name. | [optional] 
**site_slug** | **str** | Create only. Defaults to the factory name. | [optional] 

## Example

```python
from oden.models.set_device_request import SetDeviceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetDeviceRequest from a JSON string
set_device_request_instance = SetDeviceRequest.from_json(json)
# print the JSON string representation of the object
print(SetDeviceRequest.to_json())

# convert the object into a dict
set_device_request_dict = set_device_request_instance.to_dict()
# create an instance of SetDeviceRequest from a dict
set_device_request_from_dict = SetDeviceRequest.from_dict(set_device_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


