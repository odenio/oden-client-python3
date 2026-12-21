# BulkSetTargetsRequest

A list of targets to create or update together.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**targets** | [**List[Target]**](Target.md) |  | 

## Example

```python
from oden.models.bulk_set_targets_request import BulkSetTargetsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BulkSetTargetsRequest from a JSON string
bulk_set_targets_request_instance = BulkSetTargetsRequest.from_json(json)
# print the JSON string representation of the object
print(BulkSetTargetsRequest.to_json())

# convert the object into a dict
bulk_set_targets_request_dict = bulk_set_targets_request_instance.to_dict()
# create an instance of BulkSetTargetsRequest from a dict
bulk_set_targets_request_from_dict = BulkSetTargetsRequest.from_dict(bulk_set_targets_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


