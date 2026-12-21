# SetMetricGroupMappingsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mappings** | [**List[MetricGroupMapping]**](MetricGroupMapping.md) |  | 

## Example

```python
from oden.models.set_metric_group_mappings_request import SetMetricGroupMappingsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetMetricGroupMappingsRequest from a JSON string
set_metric_group_mappings_request_instance = SetMetricGroupMappingsRequest.from_json(json)
# print the JSON string representation of the object
print(SetMetricGroupMappingsRequest.to_json())

# convert the object into a dict
set_metric_group_mappings_request_dict = set_metric_group_mappings_request_instance.to_dict()
# create an instance of SetMetricGroupMappingsRequest from a dict
set_metric_group_mappings_request_from_dict = SetMetricGroupMappingsRequest.from_dict(set_metric_group_mappings_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


