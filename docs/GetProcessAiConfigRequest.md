# GetProcessAiConfigRequest

Identifies the line whose Process AI config to return.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 

## Example

```python
from oden.models.get_process_ai_config_request import GetProcessAiConfigRequest

# TODO update the JSON string below
json = "{}"
# create an instance of GetProcessAiConfigRequest from a JSON string
get_process_ai_config_request_instance = GetProcessAiConfigRequest.from_json(json)
# print the JSON string representation of the object
print(GetProcessAiConfigRequest.to_json())

# convert the object into a dict
get_process_ai_config_request_dict = get_process_ai_config_request_instance.to_dict()
# create an instance of GetProcessAiConfigRequest from a dict
get_process_ai_config_request_from_dict = GetProcessAiConfigRequest.from_dict(get_process_ai_config_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


