# DashboardUsergroupsInner

A user group (team) attached to a dashboard.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**name** | **str** |  | [optional] 

## Example

```python
from oden.models.dashboard_usergroups_inner import DashboardUsergroupsInner

# TODO update the JSON string below
json = "{}"
# create an instance of DashboardUsergroupsInner from a JSON string
dashboard_usergroups_inner_instance = DashboardUsergroupsInner.from_json(json)
# print the JSON string representation of the object
print(DashboardUsergroupsInner.to_json())

# convert the object into a dict
dashboard_usergroups_inner_dict = dashboard_usergroups_inner_instance.to_dict()
# create an instance of DashboardUsergroupsInner from a dict
dashboard_usergroups_inner_from_dict = DashboardUsergroupsInner.from_dict(dashboard_usergroups_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


