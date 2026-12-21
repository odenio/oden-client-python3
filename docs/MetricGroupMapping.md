# MetricGroupMapping

A metric's membership in a metric group. In requests, give `metric_id` and `metric_group`; `line_id` and `changed` are returned by the mapping write endpoints. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metric_id** | **UUID** |  | 
**metric_group** | [**MetricGroup**](MetricGroup.md) |  | 
**line_id** | **UUID** | The line the metric is on. | [optional] [readonly] 
**changed** | **bool** | False when the mapping was already in the requested state. | [optional] [readonly] 

## Example

```python
from oden.models.metric_group_mapping import MetricGroupMapping

# TODO update the JSON string below
json = "{}"
# create an instance of MetricGroupMapping from a JSON string
metric_group_mapping_instance = MetricGroupMapping.from_json(json)
# print the JSON string representation of the object
print(MetricGroupMapping.to_json())

# convert the object into a dict
metric_group_mapping_dict = metric_group_mapping_instance.to_dict()
# create an instance of MetricGroupMapping from a dict
metric_group_mapping_from_dict = MetricGroupMapping.from_dict(metric_group_mapping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


