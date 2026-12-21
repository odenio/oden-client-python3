# SetMachineRequest

Create (omit `id`; `name` and `device` required) or update (with `id`; omitted fields are preserved) a machine on `line`. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**line** | [**Line**](Line.md) |  | 
**name** | **str** |  | [optional] 
**device** | [**Device**](Device.md) |  | [optional] 

## Example

```python
from oden.models.set_machine_request import SetMachineRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetMachineRequest from a JSON string
set_machine_request_instance = SetMachineRequest.from_json(json)
# print the JSON string representation of the object
print(SetMachineRequest.to_json())

# convert the object into a dict
set_machine_request_dict = set_machine_request_instance.to_dict()
# create an instance of SetMachineRequest from a dict
set_machine_request_from_dict = SetMachineRequest.from_dict(set_machine_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


