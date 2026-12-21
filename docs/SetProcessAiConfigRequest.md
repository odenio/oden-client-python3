# SetProcessAiConfigRequest

The full Process AI config to save for a line.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 
**config** | **Dict[str, object]** | The full Process AI configuration document. Replaces the current config. | 
**revision** | **int** | The revision you read. When set, the save fails with 409 if the line&#39;s current revision is different. Omit when the line has no config yet.  | [optional] 

## Example

```python
from oden.models.set_process_ai_config_request import SetProcessAiConfigRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetProcessAiConfigRequest from a JSON string
set_process_ai_config_request_instance = SetProcessAiConfigRequest.from_json(json)
# print the JSON string representation of the object
print(SetProcessAiConfigRequest.to_json())

# convert the object into a dict
set_process_ai_config_request_dict = set_process_ai_config_request_instance.to_dict()
# create an instance of SetProcessAiConfigRequest from a dict
set_process_ai_config_request_from_dict = SetProcessAiConfigRequest.from_dict(set_process_ai_config_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


