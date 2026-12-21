# Metric

A metric (tag) on a line.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] [readonly] 
**name** | **str** | The tag name (the key the device sends). | [optional] 
**display_name** | **str** |  | [optional] 
**kind** | **str** | How a metric is produced. Only &#x60;raw&#x60; metrics (tags read from a device) can be written through this API. | [optional] [readonly] 
**line** | [**Line**](Line.md) |  | [optional] 
**machine** | [**SetCalculatedMetricRequestMachine**](SetCalculatedMetricRequestMachine.md) |  | [optional] 
**device_id** | **UUID** |  | [optional] [readonly] 
**unit** | [**Unit**](Unit.md) |  | [optional] 
**visible** | **bool** |  | [optional] 
**use_deltasum** | **bool** |  | [optional] 
**display_decimals** | **int** |  | [optional] 
**disabled** | **bool** |  | [optional] 
**type** | [**MetricType**](MetricType.md) |  | [optional] 
**protocol_config** | **Dict[str, object]** | The device-specific tag configuration. Not set for non-raw metrics. | [optional] 

## Example

```python
from oden.models.metric import Metric

# TODO update the JSON string below
json = "{}"
# create an instance of Metric from a JSON string
metric_instance = Metric.from_json(json)
# print the JSON string representation of the object
print(Metric.to_json())

# convert the object into a dict
metric_dict = metric_instance.to_dict()
# create an instance of Metric from a dict
metric_from_dict = Metric.from_dict(metric_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


