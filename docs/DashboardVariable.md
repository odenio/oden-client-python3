# DashboardVariable

A dashboard-level OQL variable.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** |  | 
**oql** | **str** |  | 
**description** | **str** |  | [optional] 

## Example

```python
from oden.models.dashboard_variable import DashboardVariable

# TODO update the JSON string below
json = "{}"
# create an instance of DashboardVariable from a JSON string
dashboard_variable_instance = DashboardVariable.from_json(json)
# print the JSON string representation of the object
print(DashboardVariable.to_json())

# convert the object into a dict
dashboard_variable_dict = dashboard_variable_instance.to_dict()
# create an instance of DashboardVariable from a dict
dashboard_variable_from_dict = DashboardVariable.from_dict(dashboard_variable_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


