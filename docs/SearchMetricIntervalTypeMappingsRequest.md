# SearchMetricIntervalTypeMappingsRequest

Search scope for metric mappings. `metric_id`, `lines`, or `factory` is required.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metric_id** | **UUID** |  | [optional] 
**lines** | [**List[Line]**](Line.md) |  | [optional] 
**factory** | [**Factory**](Factory.md) |  | [optional] 
**interval_type** | [**IntervalType**](IntervalType.md) |  | [optional] 

## Example

```python
from oden.models.search_metric_interval_type_mappings_request import SearchMetricIntervalTypeMappingsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchMetricIntervalTypeMappingsRequest from a JSON string
search_metric_interval_type_mappings_request_instance = SearchMetricIntervalTypeMappingsRequest.from_json(json)
# print the JSON string representation of the object
print(SearchMetricIntervalTypeMappingsRequest.to_json())

# convert the object into a dict
search_metric_interval_type_mappings_request_dict = search_metric_interval_type_mappings_request_instance.to_dict()
# create an instance of SearchMetricIntervalTypeMappingsRequest from a dict
search_metric_interval_type_mappings_request_from_dict = SearchMetricIntervalTypeMappingsRequest.from_dict(search_metric_interval_type_mappings_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


