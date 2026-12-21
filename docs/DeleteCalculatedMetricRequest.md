# DeleteCalculatedMetricRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 
**id** | **UUID** |  | 

## Example

```python
from oden.models.delete_calculated_metric_request import DeleteCalculatedMetricRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteCalculatedMetricRequest from a JSON string
delete_calculated_metric_request_instance = DeleteCalculatedMetricRequest.from_json(json)
# print the JSON string representation of the object
print(DeleteCalculatedMetricRequest.to_json())

# convert the object into a dict
delete_calculated_metric_request_dict = delete_calculated_metric_request_instance.to_dict()
# create an instance of DeleteCalculatedMetricRequest from a dict
delete_calculated_metric_request_from_dict = DeleteCalculatedMetricRequest.from_dict(delete_calculated_metric_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


