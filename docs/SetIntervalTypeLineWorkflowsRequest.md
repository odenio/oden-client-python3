# SetIntervalTypeLineWorkflowsRequest

Set the workflow of one custom interval type on one or more lines.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**interval_type** | [**IntervalType**](IntervalType.md) |  | 
**workflows** | [**List[SetIntervalTypeLineWorkflowsRequestWorkflowsInner]**](SetIntervalTypeLineWorkflowsRequestWorkflowsInner.md) |  | 

## Example

```python
from oden.models.set_interval_type_line_workflows_request import SetIntervalTypeLineWorkflowsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetIntervalTypeLineWorkflowsRequest from a JSON string
set_interval_type_line_workflows_request_instance = SetIntervalTypeLineWorkflowsRequest.from_json(json)
# print the JSON string representation of the object
print(SetIntervalTypeLineWorkflowsRequest.to_json())

# convert the object into a dict
set_interval_type_line_workflows_request_dict = set_interval_type_line_workflows_request_instance.to_dict()
# create an instance of SetIntervalTypeLineWorkflowsRequest from a dict
set_interval_type_line_workflows_request_from_dict = SetIntervalTypeLineWorkflowsRequest.from_dict(set_interval_type_line_workflows_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


