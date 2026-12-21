# SetIntervalTypeLineWorkflowsRequestWorkflowsInner

The desired workflow on one line.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 
**workflow_type** | [**IntervalTypeWorkflowType**](IntervalTypeWorkflowType.md) |  | 

## Example

```python
from oden.models.set_interval_type_line_workflows_request_workflows_inner import SetIntervalTypeLineWorkflowsRequestWorkflowsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SetIntervalTypeLineWorkflowsRequestWorkflowsInner from a JSON string
set_interval_type_line_workflows_request_workflows_inner_instance = SetIntervalTypeLineWorkflowsRequestWorkflowsInner.from_json(json)
# print the JSON string representation of the object
print(SetIntervalTypeLineWorkflowsRequestWorkflowsInner.to_json())

# convert the object into a dict
set_interval_type_line_workflows_request_workflows_inner_dict = set_interval_type_line_workflows_request_workflows_inner_instance.to_dict()
# create an instance of SetIntervalTypeLineWorkflowsRequestWorkflowsInner from a dict
set_interval_type_line_workflows_request_workflows_inner_from_dict = SetIntervalTypeLineWorkflowsRequestWorkflowsInner.from_dict(set_interval_type_line_workflows_request_workflows_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


