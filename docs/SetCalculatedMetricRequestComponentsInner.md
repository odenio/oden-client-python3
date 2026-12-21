# SetCalculatedMetricRequestComponentsInner

Binds one formula variable to a metric on a machine of the same line.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**variable_name** | **str** | The variable as it appears in &#x60;formula&#x60;. | 
**metric_name** | **str** | The name of the source metric on &#x60;machine&#x60;. | 
**machine** | [**SetCalculatedMetricRequestMachine**](SetCalculatedMetricRequestMachine.md) |  | [optional] 
**metric_id** | **UUID** | The resolved source metric. Ignored on input. | [optional] [readonly] 

## Example

```python
from oden.models.set_calculated_metric_request_components_inner import SetCalculatedMetricRequestComponentsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SetCalculatedMetricRequestComponentsInner from a JSON string
set_calculated_metric_request_components_inner_instance = SetCalculatedMetricRequestComponentsInner.from_json(json)
# print the JSON string representation of the object
print(SetCalculatedMetricRequestComponentsInner.to_json())

# convert the object into a dict
set_calculated_metric_request_components_inner_dict = set_calculated_metric_request_components_inner_instance.to_dict()
# create an instance of SetCalculatedMetricRequestComponentsInner from a dict
set_calculated_metric_request_components_inner_from_dict = SetCalculatedMetricRequestComponentsInner.from_dict(set_calculated_metric_request_components_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


