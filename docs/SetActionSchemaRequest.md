# SetActionSchemaRequest

Create (omit `id`; `name` required) or update (with `id`; omitted or null fields are preserved) an action schema. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | The schema to update. Omit to create. | [optional] 
**name** | **str** | Schema name, unique within your organization. Required on create. | [optional] 
**inputs** | **Dict[str, object]** | Input declarations: key -&gt; &#x60;{\&quot;type\&quot;: \&quot;string\&quot; | \&quot;number\&quot; | \&quot;options\&quot;, \&quot;required\&quot;: &lt;bool&gt;}&#x60;.  | [optional] 
**form_schema** | **Dict[str, object]** | JSON Schema (draft-07) for the operator form. | [optional] 
**ui_schema** | **Dict[str, object]** | react-jsonschema-form UI schema. | [optional] 
**write_template** | **Dict[str, object]** | What a submission writes, e.g. &#x60;{\&quot;Reason\&quot;: \&quot;{{formData.reason}}\&quot;, \&quot;At\&quot;: \&quot;{{now}}\&quot;}&#x60;. &#x60;{}&#x60; is spread mode.  | [optional] 
**expected_revision** | **int** | Update only: the revision you last read. The update is a 409 if the schema has changed since.  | [optional] 

## Example

```python
from oden.models.set_action_schema_request import SetActionSchemaRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetActionSchemaRequest from a JSON string
set_action_schema_request_instance = SetActionSchemaRequest.from_json(json)
# print the JSON string representation of the object
print(SetActionSchemaRequest.to_json())

# convert the object into a dict
set_action_schema_request_dict = set_action_schema_request_instance.to_dict()
# create an instance of SetActionSchemaRequest from a dict
set_action_schema_request_from_dict = SetActionSchemaRequest.from_dict(set_action_schema_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


