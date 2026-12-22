# DisableAlertRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 

## Example

```python
from oden.models.disable_alert_request import DisableAlertRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DisableAlertRequest from a JSON string
disable_alert_request_instance = DisableAlertRequest.from_json(json)
# print the JSON string representation of the object
print(DisableAlertRequest.to_json())

# convert the object into a dict
disable_alert_request_dict = disable_alert_request_instance.to_dict()
# create an instance of DisableAlertRequest from a dict
disable_alert_request_from_dict = DisableAlertRequest.from_dict(disable_alert_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


