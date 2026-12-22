# SearchUnmappedTagsRequestDevicesInner

A device that streams tags to Oden, identified by `id`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 

## Example

```python
from oden.models.search_unmapped_tags_request_devices_inner import SearchUnmappedTagsRequestDevicesInner

# TODO update the JSON string below
json = "{}"
# create an instance of SearchUnmappedTagsRequestDevicesInner from a JSON string
search_unmapped_tags_request_devices_inner_instance = SearchUnmappedTagsRequestDevicesInner.from_json(json)
# print the JSON string representation of the object
print(SearchUnmappedTagsRequestDevicesInner.to_json())

# convert the object into a dict
search_unmapped_tags_request_devices_inner_dict = search_unmapped_tags_request_devices_inner_instance.to_dict()
# create an instance of SearchUnmappedTagsRequestDevicesInner from a dict
search_unmapped_tags_request_devices_inner_from_dict = SearchUnmappedTagsRequestDevicesInner.from_dict(search_unmapped_tags_request_devices_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


