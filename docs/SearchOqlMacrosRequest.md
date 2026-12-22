# SearchOqlMacrosRequest

Filters for an OQL macro search. Omit all to list every macro.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** | Exact macro name, including its parameter signature. | [optional] 
**name_contains** | **str** | Case-insensitive substring of the macro name. | [optional] 

## Example

```python
from oden.models.search_oql_macros_request import SearchOqlMacrosRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchOqlMacrosRequest from a JSON string
search_oql_macros_request_instance = SearchOqlMacrosRequest.from_json(json)
# print the JSON string representation of the object
print(SearchOqlMacrosRequest.to_json())

# convert the object into a dict
search_oql_macros_request_dict = search_oql_macros_request_instance.to_dict()
# create an instance of SearchOqlMacrosRequest from a dict
search_oql_macros_request_from_dict = SearchOqlMacrosRequest.from_dict(search_oql_macros_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


