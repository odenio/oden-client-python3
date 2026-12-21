# SetMetricsRequestMetricsInner

One metric to create or update. With `id`, updates that metric; without it, `machine` and `name` are required and an existing metric with that name on that machine is updated, otherwise one is created. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** | The tag name (the key the device sends). Required on create; cannot be changed. | [optional] 
**display_name** | **str** | Defaults to &#x60;name&#x60; on create. | [optional] 
**machine** | [**SetCalculatedMetricRequestMachine**](SetCalculatedMetricRequestMachine.md) |  | [optional] 
**unit** | **str** | A unit name such as &#x60;kilogram&#x60; or &#x60;Celsius&#x60;; &#x60;\&quot;\&quot;&#x60; clears the unit. | [optional] 
**visible** | **bool** | Defaults to true on create. | [optional] 
**use_deltasum** | **bool** | Defaults to false on create. | [optional] 
**display_decimals** | **int** |  | [optional] 
**disabled** | **bool** | Defaults to false on create. | [optional] 
**type** | [**MetricType**](MetricType.md) |  | [optional] 
**protocol_config** | **Dict[str, object]** | The device-specific tag configuration. Replaces the whole current config when given. | [optional] 

## Example

```python
from oden.models.set_metrics_request_metrics_inner import SetMetricsRequestMetricsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SetMetricsRequestMetricsInner from a JSON string
set_metrics_request_metrics_inner_instance = SetMetricsRequestMetricsInner.from_json(json)
# print the JSON string representation of the object
print(SetMetricsRequestMetricsInner.to_json())

# convert the object into a dict
set_metrics_request_metrics_inner_dict = set_metrics_request_metrics_inner_instance.to_dict()
# create an instance of SetMetricsRequestMetricsInner from a dict
set_metrics_request_metrics_inner_from_dict = SetMetricsRequestMetricsInner.from_dict(set_metrics_request_metrics_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


