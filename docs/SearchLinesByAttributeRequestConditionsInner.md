# SearchLinesByAttributeRequestConditionsInner

One attribute condition a line must satisfy.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attribute_type** | [**AttributeType**](AttributeType.md) |  | 
**value** | **str** |  | 
**operator** | **str** | &#x60;equal&#x60;: the line carries the value. &#x60;not_equal&#x60;: it does not. | [optional] [default to LineAttributeOperatorEqual]

## Example

```python
from oden.models.search_lines_by_attribute_request_conditions_inner import SearchLinesByAttributeRequestConditionsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SearchLinesByAttributeRequestConditionsInner from a JSON string
search_lines_by_attribute_request_conditions_inner_instance = SearchLinesByAttributeRequestConditionsInner.from_json(json)
# print the JSON string representation of the object
print(SearchLinesByAttributeRequestConditionsInner.to_json())

# convert the object into a dict
search_lines_by_attribute_request_conditions_inner_dict = search_lines_by_attribute_request_conditions_inner_instance.to_dict()
# create an instance of SearchLinesByAttributeRequestConditionsInner from a dict
search_lines_by_attribute_request_conditions_inner_from_dict = SearchLinesByAttributeRequestConditionsInner.from_dict(search_lines_by_attribute_request_conditions_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


