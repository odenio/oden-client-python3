# UpdateFactoryUserRequest

The operator or monitor user to update.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**username** | **str** |  | [optional] 
**password** | **str** |  | [optional] 
**factory** | [**Factory**](Factory.md) |  | [optional] 

## Example

```python
from oden.models.update_factory_user_request import UpdateFactoryUserRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateFactoryUserRequest from a JSON string
update_factory_user_request_instance = UpdateFactoryUserRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateFactoryUserRequest.to_json())

# convert the object into a dict
update_factory_user_request_dict = update_factory_user_request_instance.to_dict()
# create an instance of UpdateFactoryUserRequest from a dict
update_factory_user_request_from_dict = UpdateFactoryUserRequest.from_dict(update_factory_user_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


