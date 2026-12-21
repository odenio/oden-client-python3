# DeleteMetricsRequest

Raw metrics on `line` to delete, by id.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 
**ids** | **List[UUID]** |  | 

## Example

```python
from oden.models.delete_metrics_request import DeleteMetricsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteMetricsRequest from a JSON string
delete_metrics_request_instance = DeleteMetricsRequest.from_json(json)
# print the JSON string representation of the object
print(DeleteMetricsRequest.to_json())

# convert the object into a dict
delete_metrics_request_dict = delete_metrics_request_instance.to_dict()
# create an instance of DeleteMetricsRequest from a dict
delete_metrics_request_from_dict = DeleteMetricsRequest.from_dict(delete_metrics_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


