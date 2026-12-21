# IntervalTypeLineWorkflow

The workflow of one custom interval type on one line.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**interval_type** | [**IntervalType**](IntervalType.md) |  | [optional] 
**line** | [**Line**](Line.md) |  | [optional] 
**workflow_type** | [**IntervalTypeWorkflowType**](IntervalTypeWorkflowType.md) |  | [optional] 

## Example

```python
from oden.models.interval_type_line_workflow import IntervalTypeLineWorkflow

# TODO update the JSON string below
json = "{}"
# create an instance of IntervalTypeLineWorkflow from a JSON string
interval_type_line_workflow_instance = IntervalTypeLineWorkflow.from_json(json)
# print the JSON string representation of the object
print(IntervalTypeLineWorkflow.to_json())

# convert the object into a dict
interval_type_line_workflow_dict = interval_type_line_workflow_instance.to_dict()
# create an instance of IntervalTypeLineWorkflow from a dict
interval_type_line_workflow_from_dict = IntervalTypeLineWorkflow.from_dict(interval_type_line_workflow_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


