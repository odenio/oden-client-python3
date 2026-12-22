# Dashboard

A dashboard and, from `get_dashboard`, its OQL modules.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**version_id** | **UUID** |  | [optional] [readonly] 
**name** | **str** |  | 
**description** | **str** |  | [optional] 
**num_columns** | **int** | Number of layout columns modules are placed in. | 
**private** | **bool** | A private dashboard is only listed for its creator. | 
**creator** | **str** | Username of the creator. | [optional] [readonly] 
**organization_id** | **UUID** |  | [readonly] 
**variables** | [**List[DashboardVariable]**](DashboardVariable.md) |  | [optional] 
**usergroups** | [**List[DashboardUsergroupsInner]**](DashboardUsergroupsInner.md) | Teams the dashboard is shared with. Returned by &#x60;search_dashboards&#x60;, &#x60;create_dashboard&#x60; and &#x60;update_dashboard&#x60;.  | [optional] 
**modules** | [**List[DashboardModule]**](DashboardModule.md) |  | [optional] 

## Example

```python
from oden.models.dashboard import Dashboard

# TODO update the JSON string below
json = "{}"
# create an instance of Dashboard from a JSON string
dashboard_instance = Dashboard.from_json(json)
# print the JSON string representation of the object
print(Dashboard.to_json())

# convert the object into a dict
dashboard_dict = dashboard_instance.to_dict()
# create an instance of Dashboard from a dict
dashboard_from_dict = Dashboard.from_dict(dashboard_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


