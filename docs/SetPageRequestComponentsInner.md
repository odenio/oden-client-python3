# SetPageRequestComponentsInner

A component to write. `id` is the existing component's id, or any unique string for a new component (replaced by a new UUID). 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**parent_id** | **str** | The &#x60;id&#x60; of another component in the same request; null or omitted for a root. | [optional] 
**type** | **str** |  | 
**parameters** | **object** | The component&#39;s settings (a JSON object). Defaults to &#x60;{}&#x60;. | [optional] 

## Example

```python
from oden.models.set_page_request_components_inner import SetPageRequestComponentsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SetPageRequestComponentsInner from a JSON string
set_page_request_components_inner_instance = SetPageRequestComponentsInner.from_json(json)
# print the JSON string representation of the object
print(SetPageRequestComponentsInner.to_json())

# convert the object into a dict
set_page_request_components_inner_dict = set_page_request_components_inner_instance.to_dict()
# create an instance of SetPageRequestComponentsInner from a dict
set_page_request_components_inner_from_dict = SetPageRequestComponentsInner.from_dict(set_page_request_components_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


