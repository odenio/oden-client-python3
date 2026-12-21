# WindowedMetric

A windowed metric (deprecated: read and delete only). Exactly one of `template_name` and `formula` is set. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** |  | [optional] 
**display_name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**visible** | **bool** |  | [optional] 
**use_deltasum** | **bool** |  | [optional] 
**unit_id** | **int** |  | [optional] 
**display_decimals** | **int** |  | [optional] 
**window_size** | **int** |  | [optional] 
**window_slide** | **int** |  | [optional] 
**template_name** | **str** |  | [optional] 
**formula** | **str** | A JavaScript expression over the source metrics&#39; &#x60;var_name&#x60;s. | [optional] 
**revision** | **int** |  | [optional] [readonly] 
**machine** | [**SetCalculatedMetricRequestMachine**](SetCalculatedMetricRequestMachine.md) |  | [optional] 
**line** | [**Line**](Line.md) |  | [optional] 
**source_metrics** | [**List[WindowedMetricSourceMetricsInner]**](WindowedMetricSourceMetricsInner.md) |  | [optional] 

## Example

```python
from oden.models.windowed_metric import WindowedMetric

# TODO update the JSON string below
json = "{}"
# create an instance of WindowedMetric from a JSON string
windowed_metric_instance = WindowedMetric.from_json(json)
# print the JSON string representation of the object
print(WindowedMetric.to_json())

# convert the object into a dict
windowed_metric_dict = windowed_metric_instance.to_dict()
# create an instance of WindowedMetric from a dict
windowed_metric_from_dict = WindowedMetric.from_dict(windowed_metric_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


