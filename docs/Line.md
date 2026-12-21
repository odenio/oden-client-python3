# Line

An entity representing a single line of production.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** |  | [optional] 
**secondary_name** | **str** |  | [optional] 
**factory** | [**Factory**](Factory.md) |  | [optional] 
**visible** | **bool** | Hidden lines are kept but not shown to users. | [optional] 
**workflow_runs** | [**WorkflowMode**](WorkflowMode.md) |  | [optional] 
**workflow_batches** | [**WorkflowMode**](WorkflowMode.md) |  | [optional] 
**workflow_states** | [**WorkflowMode**](WorkflowMode.md) |  | [optional] 
**match** | [**Match**](Match.md) |  | [optional] [default to Match.UNIQUE]

## Example

```python
from oden.models.line import Line

# TODO update the JSON string below
json = "{}"
# create an instance of Line from a JSON string
line_instance = Line.from_json(json)
# print the JSON string representation of the object
print(Line.to_json())

# convert the object into a dict
line_dict = line_instance.to_dict()
# create an instance of Line from a dict
line_from_dict = Line.from_dict(line_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


