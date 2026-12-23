# CreateFactoryUserRequest

The operator or monitor user to create.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**username** | **str** |  | 
**password** | **str** |  | 
**factory** | [**Factory**](Factory.md) |  | 

## Example

```python
from oden.models.create_factory_user_request import CreateFactoryUserRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateFactoryUserRequest from a JSON string
create_factory_user_request_instance = CreateFactoryUserRequest.from_json(json)
# print the JSON string representation of the object
print(CreateFactoryUserRequest.to_json())

# convert the object into a dict
create_factory_user_request_dict = create_factory_user_request_instance.to_dict()
# create an instance of CreateFactoryUserRequest from a dict
create_factory_user_request_from_dict = CreateFactoryUserRequest.from_dict(create_factory_user_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


