# DashboardModule

An OQL (v2) dashboard module.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**dashboard_id** | **UUID** |  | 
**name** | **str** |  | 
**description** | **str** |  | [optional] 
**statement** | **str** | The module&#39;s OQL. | 
**visualization** | **str** | Visualization type, e.g. &#x60;table&#x60;, &#x60;line_chart&#x60;, &#x60;bar&#x60;. | 
**row** | **int** |  | 
**col** | **int** | 0-based column. | 
**num_columns** | **int** | Columns the module spans. | 
**options** | **object** | Visualization options (any JSON value, usually an object). | [optional] 
**question** | **str** | Oden-admin only. | [optional] 
**interpretation** | **str** | Oden-admin only. | [optional] 

## Example

```python
from oden.models.dashboard_module import DashboardModule

# TODO update the JSON string below
json = "{}"
# create an instance of DashboardModule from a JSON string
dashboard_module_instance = DashboardModule.from_json(json)
# print the JSON string representation of the object
print(DashboardModule.to_json())

# convert the object into a dict
dashboard_module_dict = dashboard_module_instance.to_dict()
# create an instance of DashboardModule from a dict
dashboard_module_from_dict = DashboardModule.from_dict(dashboard_module_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


