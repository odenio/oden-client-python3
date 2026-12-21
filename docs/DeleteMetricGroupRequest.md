# DeleteMetricGroupRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metric_group** | [**MetricGroup**](MetricGroup.md) |  | 

## Example

```python
from oden.models.delete_metric_group_request import DeleteMetricGroupRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteMetricGroupRequest from a JSON string
delete_metric_group_request_instance = DeleteMetricGroupRequest.from_json(json)
# print the JSON string representation of the object
print(DeleteMetricGroupRequest.to_json())

# convert the object into a dict
delete_metric_group_request_dict = delete_metric_group_request_instance.to_dict()
# create an instance of DeleteMetricGroupRequest from a dict
delete_metric_group_request_from_dict = DeleteMetricGroupRequest.from_dict(delete_metric_group_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


