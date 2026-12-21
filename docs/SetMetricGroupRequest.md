# SetMetricGroupRequest

A metric group to create (no `id`) or update (with `id`). 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | The group to update. Omit to create. | [optional] 
**name** | **str** | Display name. Required on create. | [optional] 
**description** | **str** |  | [optional] 
**unit_kind_of_quantity** | **str** | What the group measures. A metric can only be mapped into a group whose kind matches the kind of the metric&#39;s unit.  | [optional] 

## Example

```python
from oden.models.set_metric_group_request import SetMetricGroupRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetMetricGroupRequest from a JSON string
set_metric_group_request_instance = SetMetricGroupRequest.from_json(json)
# print the JSON string representation of the object
print(SetMetricGroupRequest.to_json())

# convert the object into a dict
set_metric_group_request_dict = set_metric_group_request_instance.to_dict()
# create an instance of SetMetricGroupRequest from a dict
set_metric_group_request_from_dict = SetMetricGroupRequest.from_dict(set_metric_group_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


