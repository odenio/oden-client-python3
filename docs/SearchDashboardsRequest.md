# SearchDashboardsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name_contains** | **str** | Case-insensitive substring of the dashboard name. | [optional] 

## Example

```python
from oden.models.search_dashboards_request import SearchDashboardsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchDashboardsRequest from a JSON string
search_dashboards_request_instance = SearchDashboardsRequest.from_json(json)
# print the JSON string representation of the object
print(SearchDashboardsRequest.to_json())

# convert the object into a dict
search_dashboards_request_dict = search_dashboards_request_instance.to_dict()
# create an instance of SearchDashboardsRequest from a dict
search_dashboards_request_from_dict = SearchDashboardsRequest.from_dict(search_dashboards_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


