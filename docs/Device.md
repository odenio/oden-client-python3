# Device

A device: the data source in a factory that machines read tags from. When referenced from another entity, identify it by `id` or by `display_name`. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**display_name** | **str** |  | [optional] 
**factory** | [**Factory**](Factory.md) |  | [optional] 
**edge_address** | **str** |  | [optional] 
**port** | **int** |  | [optional] 
**batch_size** | **int** |  | [optional] 
**customer_slug** | **str** |  | [optional] [readonly] 
**site_slug** | **str** |  | [optional] [readonly] 

## Example

```python
from oden.models.device import Device

# TODO update the JSON string below
json = "{}"
# create an instance of Device from a JSON string
device_instance = Device.from_json(json)
# print the JSON string representation of the object
print(Device.to_json())

# convert the object into a dict
device_dict = device_instance.to_dict()
# create an instance of Device from a dict
device_from_dict = Device.from_dict(device_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


