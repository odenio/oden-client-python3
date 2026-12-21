# SetMetricIntervalTypeMappingRequest

Map a metric to a custom interval type.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metric_id** | **UUID** |  | 
**interval_type** | [**IntervalType**](IntervalType.md) |  | 

## Example

```python
from oden.models.set_metric_interval_type_mapping_request import SetMetricIntervalTypeMappingRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetMetricIntervalTypeMappingRequest from a JSON string
set_metric_interval_type_mapping_request_instance = SetMetricIntervalTypeMappingRequest.from_json(json)
# print the JSON string representation of the object
print(SetMetricIntervalTypeMappingRequest.to_json())

# convert the object into a dict
set_metric_interval_type_mapping_request_dict = set_metric_interval_type_mapping_request_instance.to_dict()
# create an instance of SetMetricIntervalTypeMappingRequest from a dict
set_metric_interval_type_mapping_request_from_dict = SetMetricIntervalTypeMappingRequest.from_dict(set_metric_interval_type_mapping_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


