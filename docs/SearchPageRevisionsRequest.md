# SearchPageRevisionsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**limit** | **int** |  | [optional] [default to 20]
**offset** | **int** |  | [optional] [default to 0]

## Example

```python
from oden.models.search_page_revisions_request import SearchPageRevisionsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchPageRevisionsRequest from a JSON string
search_page_revisions_request_instance = SearchPageRevisionsRequest.from_json(json)
# print the JSON string representation of the object
print(SearchPageRevisionsRequest.to_json())

# convert the object into a dict
search_page_revisions_request_dict = search_page_revisions_request_instance.to_dict()
# create an instance of SearchPageRevisionsRequest from a dict
search_page_revisions_request_from_dict = SearchPageRevisionsRequest.from_dict(search_page_revisions_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


