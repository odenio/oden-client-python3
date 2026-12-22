# SearchPagesRequest

Filters for a page search. All optional; omit all to list every page.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** | Case-insensitive substring of the page name. | [optional] 
**url_slug** | **str** |  | [optional] 
**label** | **str** | Matches pages carrying this label value (in any group). | [optional] 
**enabled** | **bool** |  | [optional] 

## Example

```python
from oden.models.search_pages_request import SearchPagesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchPagesRequest from a JSON string
search_pages_request_instance = SearchPagesRequest.from_json(json)
# print the JSON string representation of the object
print(SearchPagesRequest.to_json())

# convert the object into a dict
search_pages_request_dict = search_pages_request_instance.to_dict()
# create an instance of SearchPagesRequest from a dict
search_pages_request_from_dict = SearchPagesRequest.from_dict(search_pages_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


