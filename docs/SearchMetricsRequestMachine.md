# SearchMetricsRequestMachine

A machine on the line, by `id` or by `name`. ID takes precedence over name.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** |  | [optional] 

## Example

```python
from oden.models.search_metrics_request_machine import SearchMetricsRequestMachine

# TODO update the JSON string below
json = "{}"
# create an instance of SearchMetricsRequestMachine from a JSON string
search_metrics_request_machine_instance = SearchMetricsRequestMachine.from_json(json)
# print the JSON string representation of the object
print(SearchMetricsRequestMachine.to_json())

# convert the object into a dict
search_metrics_request_machine_dict = search_metrics_request_machine_instance.to_dict()
# create an instance of SearchMetricsRequestMachine from a dict
search_metrics_request_machine_from_dict = SearchMetricsRequestMachine.from_dict(search_metrics_request_machine_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


