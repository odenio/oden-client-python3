# SetMetricGroupLabelsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metric_group** | [**MetricGroup**](MetricGroup.md) |  | 
**labels** | [**List[MetricGroupLabel]**](MetricGroupLabel.md) | The complete new label set. Each label name may appear once. | 

## Example

```python
from oden.models.set_metric_group_labels_request import SetMetricGroupLabelsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetMetricGroupLabelsRequest from a JSON string
set_metric_group_labels_request_instance = SetMetricGroupLabelsRequest.from_json(json)
# print the JSON string representation of the object
print(SetMetricGroupLabelsRequest.to_json())

# convert the object into a dict
set_metric_group_labels_request_dict = set_metric_group_labels_request_instance.to_dict()
# create an instance of SetMetricGroupLabelsRequest from a dict
set_metric_group_labels_request_from_dict = SetMetricGroupLabelsRequest.from_dict(set_metric_group_labels_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


