# SearchOqlGeneratedMetricsRequest

Filters for an OQL-generated metric search. All optional; omit all to list every metric.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** | Exact &#x60;name&#x60; or &#x60;display_name&#x60;. | [optional] 
**label** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**machine_id** | **UUID** |  | [optional] 
**macro_id** | **UUID** |  | [optional] 
**line** | [**Line**](Line.md) |  | [optional] 

## Example

```python
from oden.models.search_oql_generated_metrics_request import SearchOqlGeneratedMetricsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchOqlGeneratedMetricsRequest from a JSON string
search_oql_generated_metrics_request_instance = SearchOqlGeneratedMetricsRequest.from_json(json)
# print the JSON string representation of the object
print(SearchOqlGeneratedMetricsRequest.to_json())

# convert the object into a dict
search_oql_generated_metrics_request_dict = search_oql_generated_metrics_request_instance.to_dict()
# create an instance of SearchOqlGeneratedMetricsRequest from a dict
search_oql_generated_metrics_request_from_dict = SearchOqlGeneratedMetricsRequest.from_dict(search_oql_generated_metrics_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


