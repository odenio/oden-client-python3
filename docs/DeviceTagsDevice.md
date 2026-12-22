# DeviceTagsDevice

The device streaming the tags.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**display_name** | **str** |  | [optional] 

## Example

```python
from oden.models.device_tags_device import DeviceTagsDevice

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceTagsDevice from a JSON string
device_tags_device_instance = DeviceTagsDevice.from_json(json)
# print the JSON string representation of the object
print(DeviceTagsDevice.to_json())

# convert the object into a dict
device_tags_device_dict = device_tags_device_instance.to_dict()
# create an instance of DeviceTagsDevice from a dict
device_tags_device_from_dict = DeviceTagsDevice.from_dict(device_tags_device_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


