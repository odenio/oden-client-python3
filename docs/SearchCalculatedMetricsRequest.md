# SearchCalculatedMetricsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 
**name** | **str** | Return only the calculated metric with exactly this name. | [optional] 

## Example

```python
from oden.models.search_calculated_metrics_request import SearchCalculatedMetricsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchCalculatedMetricsRequest from a JSON string
search_calculated_metrics_request_instance = SearchCalculatedMetricsRequest.from_json(json)
# print the JSON string representation of the object
print(SearchCalculatedMetricsRequest.to_json())

# convert the object into a dict
search_calculated_metrics_request_dict = search_calculated_metrics_request_instance.to_dict()
# create an instance of SearchCalculatedMetricsRequest from a dict
search_calculated_metrics_request_from_dict = SearchCalculatedMetricsRequest.from_dict(search_calculated_metrics_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


