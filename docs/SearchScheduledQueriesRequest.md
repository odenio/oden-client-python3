# SearchScheduledQueriesRequest

Filters for a scheduled query search. All optional; omit all to list every scheduled query.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**label** | **str** | Exact label. | [optional] 
**enabled** | **bool** |  | [optional] 
**interval_type** | [**IntervalType**](IntervalType.md) |  | [optional] 

## Example

```python
from oden.models.search_scheduled_queries_request import SearchScheduledQueriesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchScheduledQueriesRequest from a JSON string
search_scheduled_queries_request_instance = SearchScheduledQueriesRequest.from_json(json)
# print the JSON string representation of the object
print(SearchScheduledQueriesRequest.to_json())

# convert the object into a dict
search_scheduled_queries_request_dict = search_scheduled_queries_request_instance.to_dict()
# create an instance of SearchScheduledQueriesRequest from a dict
search_scheduled_queries_request_from_dict = SearchScheduledQueriesRequest.from_dict(search_scheduled_queries_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


