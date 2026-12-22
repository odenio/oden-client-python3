# ActionSchema

An org-level action schema: the form an operator fills in from a Page Builder `button` (which references it as `actionSchemaId`) and what a submission writes. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | The schema id; Page Builder buttons reference it as &#x60;actionSchemaId&#x60;. | [optional] 
**name** | **str** |  | [optional] 
**organization_id** | **UUID** |  | [optional] [readonly] 
**inputs** | **Dict[str, object]** | Input declarations, key -&gt; &#x60;{type, required}&#x60;. | [optional] 
**form_schema** | **Dict[str, object]** | JSON Schema (draft-07) for the operator form. | [optional] 
**ui_schema** | **Dict[str, object]** | react-jsonschema-form UI schema. | [optional] 
**write_template** | **Dict[str, object]** | What a submission writes; &#x60;{}&#x60; is spread mode. | [optional] 
**revision** | **int** | The current revision number, from 0; every update increments it. | [optional] [readonly] 
**updated_at** | **datetime** | When the current revision was written. | [optional] [readonly] 
**updated_by** | **str** | Username of whoever wrote the current revision, when known. | [optional] [readonly] 

## Example

```python
from oden.models.action_schema import ActionSchema

# TODO update the JSON string below
json = "{}"
# create an instance of ActionSchema from a JSON string
action_schema_instance = ActionSchema.from_json(json)
# print the JSON string representation of the object
print(ActionSchema.to_json())

# convert the object into a dict
action_schema_dict = action_schema_instance.to_dict()
# create an instance of ActionSchema from a dict
action_schema_from_dict = ActionSchema.from_dict(action_schema_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


