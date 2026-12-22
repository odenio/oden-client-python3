# ScrapCode

A scrap code (scrap reason) defined for a factory.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] [readonly] 
**code** | **str** | The code as it appears in scrap/yield raw data. | [optional] 
**display_name** | **str** |  | [optional] 
**factory** | [**Factory**](Factory.md) |  | [optional] 

## Example

```python
from oden.models.scrap_code import ScrapCode

# TODO update the JSON string below
json = "{}"
# create an instance of ScrapCode from a JSON string
scrap_code_instance = ScrapCode.from_json(json)
# print the JSON string representation of the object
print(ScrapCode.to_json())

# convert the object into a dict
scrap_code_dict = scrap_code_instance.to_dict()
# create an instance of ScrapCode from a dict
scrap_code_from_dict = ScrapCode.from_dict(scrap_code_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


