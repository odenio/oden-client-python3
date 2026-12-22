# ScheduledQuery

A scheduled OQL query (Turbine query, detector) and its configuration. As a `set` body: omit `id` to create, include it to update (omitted fields are preserved); send at most one of `query` and `macro_id`. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**label** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**task_type** | **str** | What a scheduled query does with its result: - &#x60;create_custom_interval&#x60;: starts and ends custom intervals as lines breach - &#x60;create_run_interval&#x60;: starts and ends runs - &#x60;create_custom_interval_bulk&#x60;: writes every returned row as an interval  | [optional] 
**schedule** | **str** | Run cadence as a duration, e.g. &#x60;60s&#x60;. | [optional] 
**query** | **str** | Inline OQL. Null when the scheduled query runs a macro. | [optional] 
**macro_id** | **UUID** | The OQL macro run instead of &#x60;query&#x60;. Null when &#x60;query&#x60; is set. | [optional] 
**variables** | **Dict[str, str]** | Static &#x60;$name&#x60; substitutions applied before execution. | [optional] 
**default_value** | **str** |  | [optional] 
**interval_type** | [**IntervalType**](IntervalType.md) |  | [optional] 
**created** | **datetime** |  | [optional] [readonly] 
**updated** | **datetime** |  | [optional] [readonly] 

## Example

```python
from oden.models.scheduled_query import ScheduledQuery

# TODO update the JSON string below
json = "{}"
# create an instance of ScheduledQuery from a JSON string
scheduled_query_instance = ScheduledQuery.from_json(json)
# print the JSON string representation of the object
print(ScheduledQuery.to_json())

# convert the object into a dict
scheduled_query_dict = scheduled_query_instance.to_dict()
# create an instance of ScheduledQuery from a dict
scheduled_query_from_dict = ScheduledQuery.from_dict(scheduled_query_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


