# CreateDashboardModuleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dashboard_id** | **UUID** |  | 
**name** | **str** |  | 
**description** | **str** |  | [optional] 
**statement** | **str** | The module&#39;s OQL. | 
**visualization** | **str** |  | 
**row** | **int** |  | [optional] [default to 0]
**col** | **int** |  | [optional] [default to 0]
**num_columns** | **int** |  | [optional] [default to 1]
**options** | **object** | Visualization options, as a JSON object or a JSON-encoded string. | [optional] 
**question** | **str** | Oden-admin only. | [optional] 
**interpretation** | **str** | Oden-admin only. | [optional] 

## Example

```python
from oden.models.create_dashboard_module_request import CreateDashboardModuleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateDashboardModuleRequest from a JSON string
create_dashboard_module_request_instance = CreateDashboardModuleRequest.from_json(json)
# print the JSON string representation of the object
print(CreateDashboardModuleRequest.to_json())

# convert the object into a dict
create_dashboard_module_request_dict = create_dashboard_module_request_instance.to_dict()
# create an instance of CreateDashboardModuleRequest from a dict
create_dashboard_module_request_from_dict = CreateDashboardModuleRequest.from_dict(create_dashboard_module_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


