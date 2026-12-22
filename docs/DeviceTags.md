# DeviceTags

The tags one device is streaming, split into those no active metric maps and a count of those it does. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**device** | [**DeviceTagsDevice**](DeviceTagsDevice.md) |  | 
**factory** | [**Factory**](Factory.md) |  | 
**unmapped_tags** | **List[str]** | Streaming tag names with no active metric mapped to them, sorted. | [readonly] 
**observed_tag_count** | **int** | Number of tags in the device&#39;s message this hour. | [readonly] 
**mapped_tag_count** | **int** | How many of the observed tags are mapped to a metric (&#x60;observed_tag_count&#x60; minus unmapped). | [readonly] 
**has_recent_message** | **bool** | False when the device sent no telemetry this hour, in which case the tag lists are empty because nothing was observed, not because everything is mapped.  | [readonly] 

## Example

```python
from oden.models.device_tags import DeviceTags

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceTags from a JSON string
device_tags_instance = DeviceTags.from_json(json)
# print the JSON string representation of the object
print(DeviceTags.to_json())

# convert the object into a dict
device_tags_dict = device_tags_instance.to_dict()
# create an instance of DeviceTags from a dict
device_tags_from_dict = DeviceTags.from_dict(device_tags_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


