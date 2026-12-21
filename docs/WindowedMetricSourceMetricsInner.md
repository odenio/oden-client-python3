# WindowedMetricSourceMetricsInner

A metric the windowed metric reads, and the variable it is bound to.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metric_id** | **UUID** |  | [optional] 
**name** | **str** |  | [optional] 
**var_name** | **str** |  | [optional] 

## Example

```python
from oden.models.windowed_metric_source_metrics_inner import WindowedMetricSourceMetricsInner

# TODO update the JSON string below
json = "{}"
# create an instance of WindowedMetricSourceMetricsInner from a JSON string
windowed_metric_source_metrics_inner_instance = WindowedMetricSourceMetricsInner.from_json(json)
# print the JSON string representation of the object
print(WindowedMetricSourceMetricsInner.to_json())

# convert the object into a dict
windowed_metric_source_metrics_inner_dict = windowed_metric_source_metrics_inner_instance.to_dict()
# create an instance of WindowedMetricSourceMetricsInner from a dict
windowed_metric_source_metrics_inner_from_dict = WindowedMetricSourceMetricsInner.from_dict(windowed_metric_source_metrics_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


