# GetPageRequest

Identify the page by `id` or `url_slug`; optionally pick a revision.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**url_slug** | **str** |  | [optional] 
**revision** | **int** | A specific revision from the page&#39;s history. | [optional] 
**draft** | **bool** | Return the most recently written revision instead of the active one. | [optional] 

## Example

```python
from oden.models.get_page_request import GetPageRequest

# TODO update the JSON string below
json = "{}"
# create an instance of GetPageRequest from a JSON string
get_page_request_instance = GetPageRequest.from_json(json)
# print the JSON string representation of the object
print(GetPageRequest.to_json())

# convert the object into a dict
get_page_request_dict = get_page_request_instance.to_dict()
# create an instance of GetPageRequest from a dict
get_page_request_from_dict = GetPageRequest.from_dict(get_page_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


