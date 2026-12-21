# SetFactoryRequest

Create (omit `id`; `name` and `timezone` required; Oden admins only) or update (with `id`; omitted fields are preserved) a factory. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**organization_id** | **UUID** | Create only, Oden admins: the organization to create the factory in. Defaults to your own. On update it must match the factory&#39;s organization.  | [optional] 
**name** | **str** |  | [optional] 
**secondary_name** | **str** |  | [optional] 
**timezone** | **str** | IANA time zone, e.g. America/New_York | [optional] 
**visible** | **bool** |  | [optional] [default to True]

## Example

```python
from oden.models.set_factory_request import SetFactoryRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetFactoryRequest from a JSON string
set_factory_request_instance = SetFactoryRequest.from_json(json)
# print the JSON string representation of the object
print(SetFactoryRequest.to_json())

# convert the object into a dict
set_factory_request_dict = set_factory_request_instance.to_dict()
# create an instance of SetFactoryRequest from a dict
set_factory_request_from_dict = SetFactoryRequest.from_dict(set_factory_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


