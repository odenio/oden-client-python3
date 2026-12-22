# SearchLinesByAttributeRequest

Conditions on line attribute values.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conditions** | [**List[SearchLinesByAttributeRequestConditionsInner]**](SearchLinesByAttributeRequestConditionsInner.md) |  | 
**combiner** | **str** | &#x60;and&#x60;: every condition must hold. &#x60;or&#x60;: at least one must. | [optional] [default to LineAttributeCombinerAnd]

## Example

```python
from oden.models.search_lines_by_attribute_request import SearchLinesByAttributeRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchLinesByAttributeRequest from a JSON string
search_lines_by_attribute_request_instance = SearchLinesByAttributeRequest.from_json(json)
# print the JSON string representation of the object
print(SearchLinesByAttributeRequest.to_json())

# convert the object into a dict
search_lines_by_attribute_request_dict = search_lines_by_attribute_request_instance.to_dict()
# create an instance of SearchLinesByAttributeRequest from a dict
search_lines_by_attribute_request_from_dict = SearchLinesByAttributeRequest.from_dict(search_lines_by_attribute_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


