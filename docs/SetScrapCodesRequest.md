# SetScrapCodesRequest

The scrap codes to ensure exist in a factory.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**factory** | [**Factory**](Factory.md) |  | 
**scrap_codes** | [**List[SetScrapCodesRequestScrapCodesInner]**](SetScrapCodesRequestScrapCodesInner.md) |  | 

## Example

```python
from oden.models.set_scrap_codes_request import SetScrapCodesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetScrapCodesRequest from a JSON string
set_scrap_codes_request_instance = SetScrapCodesRequest.from_json(json)
# print the JSON string representation of the object
print(SetScrapCodesRequest.to_json())

# convert the object into a dict
set_scrap_codes_request_dict = set_scrap_codes_request_instance.to_dict()
# create an instance of SetScrapCodesRequest from a dict
set_scrap_codes_request_from_dict = SetScrapCodesRequest.from_dict(set_scrap_codes_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


