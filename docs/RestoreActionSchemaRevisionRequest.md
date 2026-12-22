# RestoreActionSchemaRevisionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**revision** | **int** | The revision number to restore, from &#x60;search_action_schema_revisions&#x60;. | 

## Example

```python
from oden.models.restore_action_schema_revision_request import RestoreActionSchemaRevisionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RestoreActionSchemaRevisionRequest from a JSON string
restore_action_schema_revision_request_instance = RestoreActionSchemaRevisionRequest.from_json(json)
# print the JSON string representation of the object
print(RestoreActionSchemaRevisionRequest.to_json())

# convert the object into a dict
restore_action_schema_revision_request_dict = restore_action_schema_revision_request_instance.to_dict()
# create an instance of RestoreActionSchemaRevisionRequest from a dict
restore_action_schema_revision_request_from_dict = RestoreActionSchemaRevisionRequest.from_dict(restore_action_schema_revision_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


