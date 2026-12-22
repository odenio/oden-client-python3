# SearchUnmappedTagsRequest

Which devices to search. Give `factory`, `devices`, or both; at least one is required. At most 100 devices per request. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**factory** | [**Factory**](Factory.md) |  | [optional] 
**devices** | [**List[SearchUnmappedTagsRequestDevicesInner]**](SearchUnmappedTagsRequestDevicesInner.md) |  | [optional] 

## Example

```python
from oden.models.search_unmapped_tags_request import SearchUnmappedTagsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchUnmappedTagsRequest from a JSON string
search_unmapped_tags_request_instance = SearchUnmappedTagsRequest.from_json(json)
# print the JSON string representation of the object
print(SearchUnmappedTagsRequest.to_json())

# convert the object into a dict
search_unmapped_tags_request_dict = search_unmapped_tags_request_instance.to_dict()
# create an instance of SearchUnmappedTagsRequest from a dict
search_unmapped_tags_request_from_dict = SearchUnmappedTagsRequest.from_dict(search_unmapped_tags_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


