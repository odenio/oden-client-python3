# SetAlertRequest

Create (omit `id`) or update (with `id`; omitted fields are kept) a threshold alert. `lines` and `subscriptions` only add. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**kind** | [**AlertKind**](AlertKind.md) |  | [optional] 
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**active** | **bool** |  | [optional] [default to True]
**category** | [**StateCategory**](StateCategory.md) |  | [optional] 
**reason_name** | **str** | State-duration alerts only. Narrows the alert to one state reason; \&quot;\&quot; clears it. | [optional] 
**metric_group** | [**MetricGroup**](MetricGroup.md) |  | [optional] 
**bound** | [**AlertBound**](AlertBound.md) |  | [optional] 
**scale** | **float** |  | [optional] [default to 1]
**offset** | **float** |  | [optional] [default to 0]
**duration_seconds** | **int** |  | [optional] 
**lines** | [**List[Line]**](Line.md) |  | [optional] 
**subscriptions** | [**SetAlertRequestSubscriptions**](SetAlertRequestSubscriptions.md) |  | [optional] 

## Example

```python
from oden.models.set_alert_request import SetAlertRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetAlertRequest from a JSON string
set_alert_request_instance = SetAlertRequest.from_json(json)
# print the JSON string representation of the object
print(SetAlertRequest.to_json())

# convert the object into a dict
set_alert_request_dict = set_alert_request_instance.to_dict()
# create an instance of SetAlertRequest from a dict
set_alert_request_from_dict = SetAlertRequest.from_dict(set_alert_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


