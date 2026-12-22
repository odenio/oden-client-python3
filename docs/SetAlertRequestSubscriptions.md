# SetAlertRequestSubscriptions

Email subscribers to add or update. Emails already subscribed get the settings given here. Subscribers not listed are kept. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**emails** | **List[str]** |  | [optional] 
**auto_snooze_seconds** | **int** |  | [optional] 
**once_per_violation** | **bool** |  | [optional] 

## Example

```python
from oden.models.set_alert_request_subscriptions import SetAlertRequestSubscriptions

# TODO update the JSON string below
json = "{}"
# create an instance of SetAlertRequestSubscriptions from a JSON string
set_alert_request_subscriptions_instance = SetAlertRequestSubscriptions.from_json(json)
# print the JSON string representation of the object
print(SetAlertRequestSubscriptions.to_json())

# convert the object into a dict
set_alert_request_subscriptions_dict = set_alert_request_subscriptions_instance.to_dict()
# create an instance of SetAlertRequestSubscriptions from a dict
set_alert_request_subscriptions_from_dict = SetAlertRequestSubscriptions.from_dict(set_alert_request_subscriptions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


