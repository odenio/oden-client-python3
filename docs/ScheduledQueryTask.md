# ScheduledQueryTask

One scheduled execution of a scheduled query.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] [readonly] 
**scheduled_query_id** | **UUID** |  | [optional] [readonly] 
**status** | [**ScheduledQueryTaskStatus**](ScheduledQueryTaskStatus.md) |  | [optional] 
**timestamp** | **datetime** | The scheduled time the execution covers. | [optional] [readonly] 
**metadata** | **str** | Execution details as recorded by Turbine; for a failed task, the error. | [optional] [readonly] 
**retries** | **int** |  | [optional] [readonly] 

## Example

```python
from oden.models.scheduled_query_task import ScheduledQueryTask

# TODO update the JSON string below
json = "{}"
# create an instance of ScheduledQueryTask from a JSON string
scheduled_query_task_instance = ScheduledQueryTask.from_json(json)
# print the JSON string representation of the object
print(ScheduledQueryTask.to_json())

# convert the object into a dict
scheduled_query_task_dict = scheduled_query_task_instance.to_dict()
# create an instance of ScheduledQueryTask from a dict
scheduled_query_task_from_dict = ScheduledQueryTask.from_dict(scheduled_query_task_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


