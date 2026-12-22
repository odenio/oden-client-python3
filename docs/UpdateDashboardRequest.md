# UpdateDashboardRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**name** | **str** |  | [optional] 
**description** | **str** | Send an empty string to clear. | [optional] 
**private** | **bool** |  | [optional] 
**num_columns** | **int** |  | [optional] 
**variables** | [**List[DashboardVariable]**](DashboardVariable.md) |  | [optional] 
**usergroup_ids** | **List[UUID]** | The complete new set of teams; omit to keep the current teams, send an empty list to detach them all.  | [optional] 

## Example

```python
from oden.models.update_dashboard_request import UpdateDashboardRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateDashboardRequest from a JSON string
update_dashboard_request_instance = UpdateDashboardRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateDashboardRequest.to_json())

# convert the object into a dict
update_dashboard_request_dict = update_dashboard_request_instance.to_dict()
# create an instance of UpdateDashboardRequest from a dict
update_dashboard_request_from_dict = UpdateDashboardRequest.from_dict(update_dashboard_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


