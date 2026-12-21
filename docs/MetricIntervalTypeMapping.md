# MetricIntervalTypeMapping

A metric that feeds a custom interval type on its line.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metric_id** | **UUID** |  | [optional] 
**metric_name** | **str** |  | [optional] [readonly] 
**line** | [**Line**](Line.md) |  | [optional] 
**interval_type** | [**IntervalType**](IntervalType.md) |  | [optional] 
**workflow_type** | [**IntervalTypeWorkflowType**](IntervalTypeWorkflowType.md) |  | [optional] 

## Example

```python
from oden.models.metric_interval_type_mapping import MetricIntervalTypeMapping

# TODO update the JSON string below
json = "{}"
# create an instance of MetricIntervalTypeMapping from a JSON string
metric_interval_type_mapping_instance = MetricIntervalTypeMapping.from_json(json)
# print the JSON string representation of the object
print(MetricIntervalTypeMapping.to_json())

# convert the object into a dict
metric_interval_type_mapping_dict = metric_interval_type_mapping_instance.to_dict()
# create an instance of MetricIntervalTypeMapping from a dict
metric_interval_type_mapping_from_dict = MetricIntervalTypeMapping.from_dict(metric_interval_type_mapping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


