# SearchLineAttributesRequest

The lines whose attributes to return.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**lines** | [**List[Line]**](Line.md) |  | 

## Example

```python
from oden.models.search_line_attributes_request import SearchLineAttributesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchLineAttributesRequest from a JSON string
search_line_attributes_request_instance = SearchLineAttributesRequest.from_json(json)
# print the JSON string representation of the object
print(SearchLineAttributesRequest.to_json())

# convert the object into a dict
search_line_attributes_request_dict = search_line_attributes_request_instance.to_dict()
# create an instance of SearchLineAttributesRequest from a dict
search_line_attributes_request_from_dict = SearchLineAttributesRequest.from_dict(search_line_attributes_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


