# Page

A Page Builder page, as one revision. Searches return metadata only (no `variables`, `config` or `components`). 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] [readonly] 
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**url_slug** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**labels** | [**List[SetPageRequestLabelsInner]**](SetPageRequestLabelsInner.md) |  | [optional] 
**revision** | **int** |  | [optional] [readonly] 
**status** | [**PageRevisionStatus**](PageRevisionStatus.md) |  | [optional] 
**updated_at** | **datetime** | When this revision was written. | [optional] [readonly] 
**updated_by** | **str** | Username of whoever wrote this revision. | [optional] [readonly] 
**variables** | **object** | Page variables (a JSON object), e.g. the line a page is scoped to. Null when unset. | [optional] 
**config** | **object** | Page-level settings (a JSON object), e.g. &#x60;{\&quot;canvas\&quot;:{\&quot;width\&quot;:1920,\&quot;height\&quot;:1080,\&quot;fontBase\&quot;:16}}&#x60;. Null when unset. | [optional] 
**components** | [**List[PageComponent]**](PageComponent.md) |  | [optional] 

## Example

```python
from oden.models.page import Page

# TODO update the JSON string below
json = "{}"
# create an instance of Page from a JSON string
page_instance = Page.from_json(json)
# print the JSON string representation of the object
print(Page.to_json())

# convert the object into a dict
page_dict = page_instance.to_dict()
# create an instance of Page from a dict
page_from_dict = Page.from_dict(page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


