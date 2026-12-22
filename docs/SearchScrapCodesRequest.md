# SearchScrapCodesRequest

Filters for a factory's scrap codes. `factory` is required.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**factory** | [**Factory**](Factory.md) |  | 
**code** | **str** |  | [optional] 
**display_name** | **str** |  | [optional] 

## Example

```python
from oden.models.search_scrap_codes_request import SearchScrapCodesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchScrapCodesRequest from a JSON string
search_scrap_codes_request_instance = SearchScrapCodesRequest.from_json(json)
# print the JSON string representation of the object
print(SearchScrapCodesRequest.to_json())

# convert the object into a dict
search_scrap_codes_request_dict = search_scrap_codes_request_instance.to_dict()
# create an instance of SearchScrapCodesRequest from a dict
search_scrap_codes_request_from_dict = SearchScrapCodesRequest.from_dict(search_scrap_codes_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


