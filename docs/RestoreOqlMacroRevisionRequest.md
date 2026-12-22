# RestoreOqlMacroRevisionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**revision** | **int** | The revision number to restore, from &#x60;search_oql_macro_revisions&#x60;. | 

## Example

```python
from oden.models.restore_oql_macro_revision_request import RestoreOqlMacroRevisionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RestoreOqlMacroRevisionRequest from a JSON string
restore_oql_macro_revision_request_instance = RestoreOqlMacroRevisionRequest.from_json(json)
# print the JSON string representation of the object
print(RestoreOqlMacroRevisionRequest.to_json())

# convert the object into a dict
restore_oql_macro_revision_request_dict = restore_oql_macro_revision_request_instance.to_dict()
# create an instance of RestoreOqlMacroRevisionRequest from a dict
restore_oql_macro_revision_request_from_dict = RestoreOqlMacroRevisionRequest.from_dict(restore_oql_macro_revision_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


