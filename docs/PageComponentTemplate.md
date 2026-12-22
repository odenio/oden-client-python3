# PageComponentTemplate

A reusable component subtree. Create by omitting `id` (`name` and `config` required); update with `id`, where omitted fields are preserved. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**var_global** | **bool** | True for Oden&#39;s templates shared with every organization. Set on create (Oden admins only); cannot be changed on update. | [optional] 
**config** | **object** | The template body, a JSON object, normally &#x60;{\&quot;root_id\&quot;, \&quot;components\&quot;}&#x60;. | [optional] 
**revision** | **int** |  | [optional] [readonly] 
**updated_at** | **datetime** |  | [optional] [readonly] 
**updated_by** | **str** |  | [optional] [readonly] 

## Example

```python
from oden.models.page_component_template import PageComponentTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of PageComponentTemplate from a JSON string
page_component_template_instance = PageComponentTemplate.from_json(json)
# print the JSON string representation of the object
print(PageComponentTemplate.to_json())

# convert the object into a dict
page_component_template_dict = page_component_template_instance.to_dict()
# create an instance of PageComponentTemplate from a dict
page_component_template_from_dict = PageComponentTemplate.from_dict(page_component_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


