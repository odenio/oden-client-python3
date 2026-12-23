# User

A user of an organization.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**username** | **str** |  | 
**type** | [**UserType**](UserType.md) |  | 
**org_admin** | **bool** | Whether the user is an organization admin. | 
**teams** | [**List[UserTeam]**](UserTeam.md) | The teams the user is in. Not returned when creating a user. | [optional] 
**factory** | [**Factory**](Factory.md) |  | [optional] 

## Example

```python
from oden.models.user import User

# TODO update the JSON string below
json = "{}"
# create an instance of User from a JSON string
user_instance = User.from_json(json)
# print the JSON string representation of the object
print(User.to_json())

# convert the object into a dict
user_dict = user_instance.to_dict()
# create an instance of User from a dict
user_from_dict = User.from_dict(user_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


