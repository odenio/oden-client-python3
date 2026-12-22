# PageTemplate

A whole-page template.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**var_global** | **bool** | True for Oden&#39;s templates shared with every organization. | [optional] 
**config** | **object** | The template body (JSON). | [optional] 
**revision** | **int** |  | [optional] 
**updated_at** | **datetime** |  | [optional] 
**updated_by** | **str** |  | [optional] 

## Example

```python
from oden.models.page_template import PageTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of PageTemplate from a JSON string
page_template_instance = PageTemplate.from_json(json)
# print the JSON string representation of the object
print(PageTemplate.to_json())

# convert the object into a dict
page_template_dict = page_template_instance.to_dict()
# create an instance of PageTemplate from a dict
page_template_from_dict = PageTemplate.from_dict(page_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


