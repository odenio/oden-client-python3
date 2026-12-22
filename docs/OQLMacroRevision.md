# OQLMacroRevision

One historical revision of an OQL macro, as listed by `search_oql_macro_revisions`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**revision** | **int** |  | [optional] 
**name** | **str** |  | [optional] 
**expansion** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**variables** | **object** |  | [optional] 
**returns** | **object** |  | [optional] 
**update_frequency** | **object** |  | [optional] 
**var_global** | **bool** |  | [optional] 
**forge_enabled** | **bool** |  | [optional] 
**valid_from** | **datetime** | When this revision took effect. | [optional] 
**valid_to** | **datetime** | When this revision was superseded or the macro deleted; absent on the current revision. | [optional] 
**deleted** | **bool** | True on the revision that records the macro&#39;s deletion. | [optional] 
**updated_by** | **str** | Username of whoever wrote this revision, when known. | [optional] 

## Example

```python
from oden.models.oql_macro_revision import OQLMacroRevision

# TODO update the JSON string below
json = "{}"
# create an instance of OQLMacroRevision from a JSON string
oql_macro_revision_instance = OQLMacroRevision.from_json(json)
# print the JSON string representation of the object
print(OQLMacroRevision.to_json())

# convert the object into a dict
oql_macro_revision_dict = oql_macro_revision_instance.to_dict()
# create an instance of OQLMacroRevision from a dict
oql_macro_revision_from_dict = OQLMacroRevision.from_dict(oql_macro_revision_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


