# AlertSubscription

One email subscriber of an alert.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** |  | [optional] 
**auto_snooze_seconds** | **int** | After an email is sent, further emails for the same line are held back for this many seconds. | [optional] 
**once_per_violation** | **bool** | When true, at most one email is sent per violation. | [optional] 

## Example

```python
from oden.models.alert_subscription import AlertSubscription

# TODO update the JSON string below
json = "{}"
# create an instance of AlertSubscription from a JSON string
alert_subscription_instance = AlertSubscription.from_json(json)
# print the JSON string representation of the object
print(AlertSubscription.to_json())

# convert the object into a dict
alert_subscription_dict = alert_subscription_instance.to_dict()
# create an instance of AlertSubscription from a dict
alert_subscription_from_dict = AlertSubscription.from_dict(alert_subscription_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


