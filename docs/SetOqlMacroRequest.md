# SetOqlMacroRequest

Create (omit `id`; `name` and `expansion` required) or update (with `id`; omitted fields are preserved) an OQL macro. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | The macro to update. Omit to create. | [optional] 
**name** | **str** | The macro&#39;s call signature, e.g. &#x60;line_oee($line_id, $start, $end)&#x60;. Required on create. | [optional] 
**expansion** | **str** | The OQL body, with &#x60;$variable&#x60; placeholders. Required on create. | [optional] 
**description** | **str** | Human-readable description. On update, &#x60;\&quot;\&quot;&#x60; clears it. | [optional] 
**variables** | **object** | Variable definitions, a JSON object. On update, &#x60;null&#x60; clears them. | [optional] 
**returns** | **object** | Return column schema; setting it makes the macro usable as a Page Builder dataset, e.g. &#x60;[{\&quot;name\&quot;: \&quot;value\&quot;, \&quot;type\&quot;: \&quot;number\&quot;, \&quot;index\&quot;: 0}]&#x60;. On update, &#x60;null&#x60; clears it.  | [optional] 
**update_frequency** | **object** | Polling interval configuration, a JSON object. On update, &#x60;null&#x60; clears it. | [optional] 
**forge_enabled** | **bool** | Whether Forge may use the macro. Oden admins only. | [optional] 
**var_global** | **bool** | Create only: true creates a global macro shared by every organization instead of one in your organization. Oden admins only. Ignored on update; a macro&#39;s owner never changes.  | [optional] 

## Example

```python
from oden.models.set_oql_macro_request import SetOqlMacroRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetOqlMacroRequest from a JSON string
set_oql_macro_request_instance = SetOqlMacroRequest.from_json(json)
# print the JSON string representation of the object
print(SetOqlMacroRequest.to_json())

# convert the object into a dict
set_oql_macro_request_dict = set_oql_macro_request_instance.to_dict()
# create an instance of SetOqlMacroRequest from a dict
set_oql_macro_request_from_dict = SetOqlMacroRequest.from_dict(set_oql_macro_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


