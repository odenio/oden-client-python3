# CloneDashboardRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source_dashboard_id** | **UUID** |  | 
**name** | **str** |  | 
**description** | **str** | Copied from the source when omitted. | [optional] 
**private** | **bool** |  | [optional] [default to False]
**num_columns** | **int** | Copied from the source when omitted. | [optional] 
**variables** | [**List[DashboardVariable]**](DashboardVariable.md) | Copied from the source when omitted. | [optional] 
**usergroup_ids** | **List[UUID]** | User groups (teams) of your organization to attach. | [optional] 
**module_name_replacements** | **Dict[str, str]** | New module names keyed by the exact source module name. | [optional] 

## Example

```python
from oden.models.clone_dashboard_request import CloneDashboardRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CloneDashboardRequest from a JSON string
clone_dashboard_request_instance = CloneDashboardRequest.from_json(json)
# print the JSON string representation of the object
print(CloneDashboardRequest.to_json())

# convert the object into a dict
clone_dashboard_request_dict = clone_dashboard_request_instance.to_dict()
# create an instance of CloneDashboardRequest from a dict
clone_dashboard_request_from_dict = CloneDashboardRequest.from_dict(clone_dashboard_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


