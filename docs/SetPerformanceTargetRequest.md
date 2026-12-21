# SetPerformanceTargetRequest

A target for a product on a line's performance metric group. The metric group is found from the line, so it is not part of the input. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 
**product** | [**Product**](Product.md) |  | 
**target_value** | **float** | The target rate. Required; a request without it is rejected with 400. | [optional] 
**lsl** | **float** | Lower specification limit. Defaults to 90% of &#x60;target_value&#x60;. | [optional] 
**usl** | **float** | Upper specification limit. Defaults to 110% of &#x60;target_value&#x60;. | [optional] 

## Example

```python
from oden.models.set_performance_target_request import SetPerformanceTargetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetPerformanceTargetRequest from a JSON string
set_performance_target_request_instance = SetPerformanceTargetRequest.from_json(json)
# print the JSON string representation of the object
print(SetPerformanceTargetRequest.to_json())

# convert the object into a dict
set_performance_target_request_dict = set_performance_target_request_instance.to_dict()
# create an instance of SetPerformanceTargetRequest from a dict
set_performance_target_request_from_dict = SetPerformanceTargetRequest.from_dict(set_performance_target_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


