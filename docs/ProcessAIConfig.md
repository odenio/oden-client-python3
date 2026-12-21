# ProcessAIConfig

One revision of a line's Process AI config.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**frontend_config_id** | **UUID** | Id of the stored config. Absent for a legacy config that has not been saved in the stage-based format yet. | [optional] [readonly] 
**line** | [**Line**](Line.md) |  | [optional] 
**revision** | **int** | Revision number, starting at 0. Pass it to &#x60;set_process_ai_config&#x60; for optimistic concurrency. | [optional] [readonly] 
**valid_from** | **datetime** | When this revision became active. | [optional] [readonly] 
**valid_to** | **datetime** | When this revision was superseded. Absent for the current revision. | [optional] [readonly] 
**updated_by_user_id** | **UUID** | Id of the user who saved this revision. | [optional] [readonly] 
**updated_by_username** | **str** | Username of the user who saved this revision. | [optional] [readonly] 
**config** | **Dict[str, object]** | The full Process AI configuration document. | [optional] 

## Example

```python
from oden.models.process_ai_config import ProcessAIConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ProcessAIConfig from a JSON string
process_ai_config_instance = ProcessAIConfig.from_json(json)
# print the JSON string representation of the object
print(ProcessAIConfig.to_json())

# convert the object into a dict
process_ai_config_dict = process_ai_config_instance.to_dict()
# create an instance of ProcessAIConfig from a dict
process_ai_config_from_dict = ProcessAIConfig.from_dict(process_ai_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


