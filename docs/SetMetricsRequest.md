# SetMetricsRequest

Raw metrics to create or update so that they end up on `line`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 
**metrics** | [**List[SetMetricsRequestMetricsInner]**](SetMetricsRequestMetricsInner.md) |  | 

## Example

```python
from oden.models.set_metrics_request import SetMetricsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetMetricsRequest from a JSON string
set_metrics_request_instance = SetMetricsRequest.from_json(json)
# print the JSON string representation of the object
print(SetMetricsRequest.to_json())

# convert the object into a dict
set_metrics_request_dict = set_metrics_request_instance.to_dict()
# create an instance of SetMetricsRequest from a dict
set_metrics_request_from_dict = SetMetricsRequest.from_dict(set_metrics_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


