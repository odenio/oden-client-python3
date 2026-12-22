# SearchScheduledQueryTasksRequest

Filters for a scheduled query task search.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**scheduled_query** | [**SearchUnmappedTagsRequestDevicesInner**](SearchUnmappedTagsRequestDevicesInner.md) |  | [optional] 
**start** | **datetime** |  | 
**end** | **datetime** | Exclusive; at most 24 hours after &#x60;start&#x60;. | 
**status** | [**List[ScheduledQueryTaskStatus]**](ScheduledQueryTaskStatus.md) | Defaults to &#x60;[failed]&#x60;. | [optional] 

## Example

```python
from oden.models.search_scheduled_query_tasks_request import SearchScheduledQueryTasksRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchScheduledQueryTasksRequest from a JSON string
search_scheduled_query_tasks_request_instance = SearchScheduledQueryTasksRequest.from_json(json)
# print the JSON string representation of the object
print(SearchScheduledQueryTasksRequest.to_json())

# convert the object into a dict
search_scheduled_query_tasks_request_dict = search_scheduled_query_tasks_request_instance.to_dict()
# create an instance of SearchScheduledQueryTasksRequest from a dict
search_scheduled_query_tasks_request_from_dict = SearchScheduledQueryTasksRequest.from_dict(search_scheduled_query_tasks_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


