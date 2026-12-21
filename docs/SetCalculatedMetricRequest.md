# SetCalculatedMetricRequest

Create (omit `id`; `machine`, `name`, `formula` and `components` required) or update (with `id`; omitted fields are preserved) a calculated metric on `line`. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 
**id** | **UUID** |  | [optional] 
**machine** | [**SetCalculatedMetricRequestMachine**](SetCalculatedMetricRequestMachine.md) |  | [optional] 
**name** | **str** |  | [optional] 
**display_name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**visible** | **bool** | Defaults to false on create. | [optional] 
**use_deltasum** | **bool** | Defaults to false on create. | [optional] 
**unit_id** | **int** | A unit id, as listed by Oden&#39;s units. | [optional] 
**display_decimals** | **int** |  | [optional] 
**formula** | **str** |  | [optional] 
**components** | [**List[SetCalculatedMetricRequestComponentsInner]**](SetCalculatedMetricRequestComponentsInner.md) |  | [optional] 

## Example

```python
from oden.models.set_calculated_metric_request import SetCalculatedMetricRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetCalculatedMetricRequest from a JSON string
set_calculated_metric_request_instance = SetCalculatedMetricRequest.from_json(json)
# print the JSON string representation of the object
print(SetCalculatedMetricRequest.to_json())

# convert the object into a dict
set_calculated_metric_request_dict = set_calculated_metric_request_instance.to_dict()
# create an instance of SetCalculatedMetricRequest from a dict
set_calculated_metric_request_from_dict = SetCalculatedMetricRequest.from_dict(set_calculated_metric_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


