# SearchMetricsRequest

Filters for a metric search on one line. `line` is required; the other filters are combined with AND.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 
**id** | **UUID** |  | [optional] 
**name** | **str** | Exact tag name. | [optional] 
**display_name** | **str** | Exact display name. | [optional] 
**machine** | [**SetCalculatedMetricRequestMachine**](SetCalculatedMetricRequestMachine.md) |  | [optional] 
**metric_group** | [**MetricGroup**](MetricGroup.md) |  | [optional] 

## Example

```python
from oden.models.search_metrics_request import SearchMetricsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchMetricsRequest from a JSON string
search_metrics_request_instance = SearchMetricsRequest.from_json(json)
# print the JSON string representation of the object
print(SearchMetricsRequest.to_json())

# convert the object into a dict
search_metrics_request_dict = search_metrics_request_instance.to_dict()
# create an instance of SearchMetricsRequest from a dict
search_metrics_request_from_dict = SearchMetricsRequest.from_dict(search_metrics_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


