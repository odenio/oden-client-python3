# SetLineRequest

Create (omit `id`; `name` and `factory` required) or update (with `id`; omitted fields are preserved) a line. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** |  | [optional] 
**secondary_name** | **str** |  | [optional] 
**factory** | [**Factory**](Factory.md) |  | [optional] 
**visible** | **bool** |  | [optional] [default to True]
**workflow_runs** | [**WorkflowMode**](WorkflowMode.md) |  | [optional] 
**workflow_batches** | [**WorkflowMode**](WorkflowMode.md) |  | [optional] 
**workflow_states** | [**WorkflowMode**](WorkflowMode.md) |  | [optional] 

## Example

```python
from oden.models.set_line_request import SetLineRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetLineRequest from a JSON string
set_line_request_instance = SetLineRequest.from_json(json)
# print the JSON string representation of the object
print(SetLineRequest.to_json())

# convert the object into a dict
set_line_request_dict = set_line_request_instance.to_dict()
# create an instance of SetLineRequest from a dict
set_line_request_from_dict = SetLineRequest.from_dict(set_line_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


