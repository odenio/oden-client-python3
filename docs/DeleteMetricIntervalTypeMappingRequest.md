# DeleteMetricIntervalTypeMappingRequest

Unmap a metric from its custom interval type.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metric_id** | **UUID** |  | 

## Example

```python
from oden.models.delete_metric_interval_type_mapping_request import DeleteMetricIntervalTypeMappingRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteMetricIntervalTypeMappingRequest from a JSON string
delete_metric_interval_type_mapping_request_instance = DeleteMetricIntervalTypeMappingRequest.from_json(json)
# print the JSON string representation of the object
print(DeleteMetricIntervalTypeMappingRequest.to_json())

# convert the object into a dict
delete_metric_interval_type_mapping_request_dict = delete_metric_interval_type_mapping_request_instance.to_dict()
# create an instance of DeleteMetricIntervalTypeMappingRequest from a dict
delete_metric_interval_type_mapping_request_from_dict = DeleteMetricIntervalTypeMappingRequest.from_dict(delete_metric_interval_type_mapping_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


