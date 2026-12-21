# CalculatedMetric

A calculated metric: `formula` evaluated over `components`, each bound to a metric on a machine of the same line. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**numeric_id** | **int** |  | [optional] [readonly] 
**name** | **str** |  | [optional] 
**display_name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**visible** | **bool** |  | [optional] 
**use_deltasum** | **bool** |  | [optional] 
**unit_id** | **int** |  | [optional] 
**display_decimals** | **int** |  | [optional] 
**formula** | **str** |  | [optional] 
**machine** | [**SetCalculatedMetricRequestMachine**](SetCalculatedMetricRequestMachine.md) |  | [optional] 
**line** | [**Line**](Line.md) |  | [optional] 
**components** | [**List[SetCalculatedMetricRequestComponentsInner]**](SetCalculatedMetricRequestComponentsInner.md) |  | [optional] 

## Example

```python
from oden.models.calculated_metric import CalculatedMetric

# TODO update the JSON string below
json = "{}"
# create an instance of CalculatedMetric from a JSON string
calculated_metric_instance = CalculatedMetric.from_json(json)
# print the JSON string representation of the object
print(CalculatedMetric.to_json())

# convert the object into a dict
calculated_metric_dict = calculated_metric_instance.to_dict()
# create an instance of CalculatedMetric from a dict
calculated_metric_from_dict = CalculatedMetric.from_dict(calculated_metric_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


