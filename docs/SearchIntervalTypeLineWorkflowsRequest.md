# SearchIntervalTypeLineWorkflowsRequest

Search scope for per-line workflows. `lines` or `factory` is required.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**interval_type** | [**IntervalType**](IntervalType.md) |  | [optional] 
**lines** | [**List[Line]**](Line.md) |  | [optional] 
**factory** | [**Factory**](Factory.md) |  | [optional] 

## Example

```python
from oden.models.search_interval_type_line_workflows_request import SearchIntervalTypeLineWorkflowsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchIntervalTypeLineWorkflowsRequest from a JSON string
search_interval_type_line_workflows_request_instance = SearchIntervalTypeLineWorkflowsRequest.from_json(json)
# print the JSON string representation of the object
print(SearchIntervalTypeLineWorkflowsRequest.to_json())

# convert the object into a dict
search_interval_type_line_workflows_request_dict = search_interval_type_line_workflows_request_instance.to_dict()
# create an instance of SearchIntervalTypeLineWorkflowsRequest from a dict
search_interval_type_line_workflows_request_from_dict = SearchIntervalTypeLineWorkflowsRequest.from_dict(search_interval_type_line_workflows_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


