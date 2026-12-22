# ActionSchemaRevision

One historical revision of an action schema.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] [readonly] 
**revision** | **int** |  | [optional] [readonly] 
**name** | **str** |  | [optional] [readonly] 
**inputs** | **Dict[str, object]** |  | [optional] 
**form_schema** | **Dict[str, object]** |  | [optional] 
**ui_schema** | **Dict[str, object]** |  | [optional] 
**write_template** | **Dict[str, object]** |  | [optional] 
**valid_from** | **datetime** | When this revision took effect. | [optional] [readonly] 
**valid_to** | **datetime** | When this revision was superseded or the schema deleted; absent on the current revision. | [optional] [readonly] 
**updated_by** | **str** | Username of whoever wrote this revision, when known. | [optional] [readonly] 

## Example

```python
from oden.models.action_schema_revision import ActionSchemaRevision

# TODO update the JSON string below
json = "{}"
# create an instance of ActionSchemaRevision from a JSON string
action_schema_revision_instance = ActionSchemaRevision.from_json(json)
# print the JSON string representation of the object
print(ActionSchemaRevision.to_json())

# convert the object into a dict
action_schema_revision_dict = action_schema_revision_instance.to_dict()
# create an instance of ActionSchemaRevision from a dict
action_schema_revision_from_dict = ActionSchemaRevision.from_dict(action_schema_revision_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


