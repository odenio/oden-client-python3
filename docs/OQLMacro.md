# OQLMacro

An OQL macro: a named, parameterized OQL expansion owned by an organization, or global (no organization) and shared by every organization. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | The macro id; Page Builder components reference it as &#x60;datasetId&#x60;. | [optional] 
**name** | **str** | The macro&#39;s call signature, e.g. &#x60;line_oee($line_id, $start, $end)&#x60;. | [optional] 
**expansion** | **str** | The OQL body, with &#x60;$variable&#x60; placeholders. | [optional] 
**description** | **str** |  | [optional] 
**variables** | **object** | Variable definitions (a JSON object), when set. | [optional] 
**returns** | **object** | Return column schema (JSON), when set. Its presence makes the macro a Page Builder dataset. | [optional] 
**update_frequency** | **object** | Polling interval configuration (JSON), when set. | [optional] 
**is_dataset** | **bool** | True when the macro has a &#x60;returns&#x60; schema. | [optional] [readonly] 
**var_global** | **bool** | True for Oden&#39;s global macros, which have no organization and are shared by all organizations. | [optional] 
**forge_enabled** | **bool** |  | [optional] 
**revision** | **int** | The current revision number; every update increments it. | [optional] [readonly] 
**created_at** | **datetime** |  | [optional] [readonly] 
**updated_at** | **datetime** |  | [optional] [readonly] 
**updated_by** | **str** | Username of whoever wrote the current revision, when known. | [optional] [readonly] 

## Example

```python
from oden.models.oql_macro import OQLMacro

# TODO update the JSON string below
json = "{}"
# create an instance of OQLMacro from a JSON string
oql_macro_instance = OQLMacro.from_json(json)
# print the JSON string representation of the object
print(OQLMacro.to_json())

# convert the object into a dict
oql_macro_dict = oql_macro_instance.to_dict()
# create an instance of OQLMacro from a dict
oql_macro_from_dict = OQLMacro.from_dict(oql_macro_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


