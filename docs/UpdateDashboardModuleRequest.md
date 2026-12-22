# UpdateDashboardModuleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**name** | **str** |  | [optional] 
**description** | **str** | Send an empty string to clear. | [optional] 
**statement** | **str** |  | [optional] 
**visualization** | **str** |  | [optional] 
**row** | **int** |  | [optional] 
**col** | **int** |  | [optional] 
**num_columns** | **int** |  | [optional] 
**options** | **object** | Visualization options, as a JSON object or a JSON-encoded string. | [optional] 
**question** | **str** | Oden-admin only. Omit to keep; send an empty string to clear. | [optional] 
**interpretation** | **str** | Oden-admin only. Omit to keep; send an empty string to clear. | [optional] 

## Example

```python
from oden.models.update_dashboard_module_request import UpdateDashboardModuleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateDashboardModuleRequest from a JSON string
update_dashboard_module_request_instance = UpdateDashboardModuleRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateDashboardModuleRequest.to_json())

# convert the object into a dict
update_dashboard_module_request_dict = update_dashboard_module_request_instance.to_dict()
# create an instance of UpdateDashboardModuleRequest from a dict
update_dashboard_module_request_from_dict = UpdateDashboardModuleRequest.from_dict(update_dashboard_module_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


