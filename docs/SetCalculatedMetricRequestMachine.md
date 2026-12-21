# SetCalculatedMetricRequestMachine

A machine on the line, by `id` or by `name`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** |  | [optional] 

## Example

```python
from oden.models.set_calculated_metric_request_machine import SetCalculatedMetricRequestMachine

# TODO update the JSON string below
json = "{}"
# create an instance of SetCalculatedMetricRequestMachine from a JSON string
set_calculated_metric_request_machine_instance = SetCalculatedMetricRequestMachine.from_json(json)
# print the JSON string representation of the object
print(SetCalculatedMetricRequestMachine.to_json())

# convert the object into a dict
set_calculated_metric_request_machine_dict = set_calculated_metric_request_machine_instance.to_dict()
# create an instance of SetCalculatedMetricRequestMachine from a dict
set_calculated_metric_request_machine_from_dict = SetCalculatedMetricRequestMachine.from_dict(set_calculated_metric_request_machine_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


