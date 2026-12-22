# SearchAlertsRequest

Filters for an alert search. Omit all of them to list every alert.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** |  | [optional] 
**kind** | [**AlertKind**](AlertKind.md) |  | [optional] 
**active** | **bool** |  | [optional] 

## Example

```python
from oden.models.search_alerts_request import SearchAlertsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchAlertsRequest from a JSON string
search_alerts_request_instance = SearchAlertsRequest.from_json(json)
# print the JSON string representation of the object
print(SearchAlertsRequest.to_json())

# convert the object into a dict
search_alerts_request_dict = search_alerts_request_instance.to_dict()
# create an instance of SearchAlertsRequest from a dict
search_alerts_request_from_dict = SearchAlertsRequest.from_dict(search_alerts_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


