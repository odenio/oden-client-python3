# Alert

A threshold alert and its subscribers.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**kind** | [**AlertKind**](AlertKind.md) |  | [optional] 
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**active** | **bool** | False when the alert is disabled and does not fire. | [optional] 
**category** | [**StateCategory**](StateCategory.md) |  | [optional] 
**reason_name** | **str** | State-duration alerts only. The state reason the alert is narrowed to, if any. | [optional] 
**metric_group** | [**MetricGroup**](MetricGroup.md) |  | [optional] 
**bound** | [**AlertBound**](AlertBound.md) |  | [optional] 
**scale** | **float** | Target alerts only. Multiplies the target limit. | [optional] 
**offset** | **float** | Target alerts only. Added to the scaled target limit. | [optional] 
**duration_seconds** | **int** | How long the condition must hold before the alert fires. | [optional] 
**lines** | [**List[Line]**](Line.md) | The lines the alert watches. Omitted for state-duration alerts, except in the response that creates one, because the platform cannot list their lines yet.  | [optional] 
**subscriptions** | [**List[AlertSubscription]**](AlertSubscription.md) |  | [optional] 

## Example

```python
from oden.models.alert import Alert

# TODO update the JSON string below
json = "{}"
# create an instance of Alert from a JSON string
alert_instance = Alert.from_json(json)
# print the JSON string representation of the object
print(Alert.to_json())

# convert the object into a dict
alert_dict = alert_instance.to_dict()
# create an instance of Alert from a dict
alert_from_dict = Alert.from_dict(alert_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


