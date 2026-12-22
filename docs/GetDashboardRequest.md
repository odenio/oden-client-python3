# GetDashboardRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dashboard** | [**SearchUnmappedTagsRequestDevicesInner**](SearchUnmappedTagsRequestDevicesInner.md) |  | 

## Example

```python
from oden.models.get_dashboard_request import GetDashboardRequest

# TODO update the JSON string below
json = "{}"
# create an instance of GetDashboardRequest from a JSON string
get_dashboard_request_instance = GetDashboardRequest.from_json(json)
# print the JSON string representation of the object
print(GetDashboardRequest.to_json())

# convert the object into a dict
get_dashboard_request_dict = get_dashboard_request_instance.to_dict()
# create an instance of GetDashboardRequest from a dict
get_dashboard_request_from_dict = GetDashboardRequest.from_dict(get_dashboard_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


