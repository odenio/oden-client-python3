# SearchUsersRequest

User search. All filters are optional and combine.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**username** | **str** |  | [optional] 
**type** | [**UserType**](UserType.md) |  | [optional] 
**org_admin** | **bool** |  | [optional] 

## Example

```python
from oden.models.search_users_request import SearchUsersRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchUsersRequest from a JSON string
search_users_request_instance = SearchUsersRequest.from_json(json)
# print the JSON string representation of the object
print(SearchUsersRequest.to_json())

# convert the object into a dict
search_users_request_dict = search_users_request_instance.to_dict()
# create an instance of SearchUsersRequest from a dict
search_users_request_from_dict = SearchUsersRequest.from_dict(search_users_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


