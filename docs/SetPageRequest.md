# SetPageRequest

Create (omit `id`; `name` and `url_slug` required) or save a new revision (with `id`) of a page. On update, omitted fields are preserved, but `components`, when sent, replaces the whole component tree. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** |  | [optional] 
**description** | **str** | Send an empty string to clear. | [optional] 
**url_slug** | **str** | The page&#39;s URL path segment, unique within your organization. | [optional] 
**enabled** | **bool** |  | [optional] [default to True]
**labels** | [**List[SetPageRequestLabelsInner]**](SetPageRequestLabelsInner.md) | Replaces the page&#39;s labels. Send an empty list to clear. | [optional] 
**variables** | **object** | Page variables (a JSON object). Replaces the current value. | [optional] 
**config** | **object** | Page-level settings (a JSON object). Replaces the current value. | [optional] 
**components** | [**List[SetPageRequestComponentsInner]**](SetPageRequestComponentsInner.md) | The whole component tree. Omit to keep the current tree. | [optional] 
**as_draft** | **bool** | Save as an unpublished draft (update only). | [optional] [default to False]
**expected_revision** | **int** | Refuse the write with 409 unless the page&#39;s latest revision is this number (update only). | [optional] 

## Example

```python
from oden.models.set_page_request import SetPageRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetPageRequest from a JSON string
set_page_request_instance = SetPageRequest.from_json(json)
# print the JSON string representation of the object
print(SetPageRequest.to_json())

# convert the object into a dict
set_page_request_dict = set_page_request_instance.to_dict()
# create an instance of SetPageRequest from a dict
set_page_request_from_dict = SetPageRequest.from_dict(set_page_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


