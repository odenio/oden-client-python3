# SearchOqlMacroRevisionsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | The macro whose revisions to list. | 
**limit** | **int** | Maximum number of revisions to return, newest first. | [optional] [default to 20]

## Example

```python
from oden.models.search_oql_macro_revisions_request import SearchOqlMacroRevisionsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchOqlMacroRevisionsRequest from a JSON string
search_oql_macro_revisions_request_instance = SearchOqlMacroRevisionsRequest.from_json(json)
# print the JSON string representation of the object
print(SearchOqlMacroRevisionsRequest.to_json())

# convert the object into a dict
search_oql_macro_revisions_request_dict = search_oql_macro_revisions_request_instance.to_dict()
# create an instance of SearchOqlMacroRevisionsRequest from a dict
search_oql_macro_revisions_request_from_dict = SearchOqlMacroRevisionsRequest.from_dict(search_oql_macro_revisions_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


