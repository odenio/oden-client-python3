# SearchProcessAiConfigRevisionsRequest

Identifies the line whose Process AI config revisions to list.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 
**limit** | **int** | Maximum number of revisions to return, newest first. | [optional] [default to 10]

## Example

```python
from oden.models.search_process_ai_config_revisions_request import SearchProcessAiConfigRevisionsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchProcessAiConfigRevisionsRequest from a JSON string
search_process_ai_config_revisions_request_instance = SearchProcessAiConfigRevisionsRequest.from_json(json)
# print the JSON string representation of the object
print(SearchProcessAiConfigRevisionsRequest.to_json())

# convert the object into a dict
search_process_ai_config_revisions_request_dict = search_process_ai_config_revisions_request_instance.to_dict()
# create an instance of SearchProcessAiConfigRevisionsRequest from a dict
search_process_ai_config_revisions_request_from_dict = SearchProcessAiConfigRevisionsRequest.from_dict(search_process_ai_config_revisions_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


