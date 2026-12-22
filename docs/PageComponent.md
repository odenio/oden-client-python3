# PageComponent

One node of a page's component tree.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**parent_id** | **UUID** | The parent component; null for a root. | [optional] 
**type** | **str** | Component type, e.g. &#x60;grid&#x60;, &#x60;gridTile&#x60;, &#x60;value&#x60;, &#x60;lineChart&#x60;, &#x60;bar&#x60;, &#x60;sidebar&#x60;, &#x60;alarms&#x60;, &#x60;text&#x60;, &#x60;collection&#x60;, &#x60;button&#x60;. | 
**parameters** | **object** | The component&#39;s settings (a JSON object). Datasets are bound with &#x60;dataset.datasetId&#x60; (an OQL macro id). | [optional] 

## Example

```python
from oden.models.page_component import PageComponent

# TODO update the JSON string below
json = "{}"
# create an instance of PageComponent from a JSON string
page_component_instance = PageComponent.from_json(json)
# print the JSON string representation of the object
print(PageComponent.to_json())

# convert the object into a dict
page_component_dict = page_component_instance.to_dict()
# create an instance of PageComponent from a dict
page_component_from_dict = PageComponent.from_dict(page_component_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


