# oden.AlertsApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**disable_alert**](AlertsApi.md#disable_alert) | **POST** /v2/alert/disable | Disable a threshold alert
[**search_alerts**](AlertsApi.md#search_alerts) | **POST** /v2/alert/search | Search threshold alerts
[**set_alert**](AlertsApi.md#set_alert) | **POST** /v2/alert/set | Create or update a threshold alert


# **disable_alert**
> Alert disable_alert(search_unmapped_tags_request_devices_inner)

Disable a threshold alert

Stops an alert from firing by setting `active: false`. Alerts cannot be
deleted: a disabled alert keeps its definition, lines and subscribers,
still appears in `search_alerts`, and comes back with `set_alert` and
`active: true`. Disabling an alert that is already disabled returns it
unchanged.

Requires an organization admin token, plus write permission on a target
alert's lines. A state-duration alert's lines cannot be read yet, so
disabling one checks only the organization admin role.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.alert import Alert
from oden.models.search_unmapped_tags_request_devices_inner import SearchUnmappedTagsRequestDevicesInner
from oden.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.oden.app
# See configuration.py for a list of all supported configuration parameters.
configuration = oden.Configuration(
    host = "https://api.oden.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with oden.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = oden.AlertsApi(api_client)
    search_unmapped_tags_request_devices_inner = {"id":"0b0f5a8e-3c1d-4e2f-9a7b-6c5d4e3f2a1b"} # SearchUnmappedTagsRequestDevicesInner | 

    try:
        # Disable a threshold alert
        api_response = api_instance.disable_alert(search_unmapped_tags_request_devices_inner)
        print("The response of AlertsApi->disable_alert:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AlertsApi->disable_alert: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_unmapped_tags_request_devices_inner** | [**SearchUnmappedTagsRequestDevicesInner**](SearchUnmappedTagsRequestDevicesInner.md)|  | 

### Return type

[**Alert**](Alert.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The alert after it was disabled. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_alerts**
> List[Alert] search_alerts(search_alerts_request)

Search threshold alerts

Returns your organization's threshold alerts (the platform's "Manage
Organization - Alerts"), optionally filtered by `id`, exact `name`,
`kind`, or `active`. Omit every filter to list all alerts, enabled and
disabled.

There are two kinds:
- `target`: fires when a metric group's value on a line stays past a
  limit derived from the running product's target for at least
  `duration_seconds`, while the line is in `category`. The limit is
  `usl * scale + offset` for `bound: upper` and `lsl * scale + offset`
  for `bound: lower`.
- `state_duration`: fires when a line stays in `category` (and, if set,
  the state reason `reason_name`) for at least `duration_seconds`.

Each alert lists its email `subscriptions`. `lines` is listed for target
alerts. It is omitted for state-duration alerts because the platform
cannot list their lines yet.

Any user in the organization may search. Target alerts on lines you
cannot read are left out.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.alert import Alert
from oden.models.search_alerts_request import SearchAlertsRequest
from oden.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.oden.app
# See configuration.py for a list of all supported configuration parameters.
configuration = oden.Configuration(
    host = "https://api.oden.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with oden.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = oden.AlertsApi(api_client)
    search_alerts_request = {} # SearchAlertsRequest | 

    try:
        # Search threshold alerts
        api_response = api_instance.search_alerts(search_alerts_request)
        print("The response of AlertsApi->search_alerts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AlertsApi->search_alerts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_alerts_request** | [**SearchAlertsRequest**](SearchAlertsRequest.md)|  | 

### Return type

[**List[Alert]**](Alert.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching alerts. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_alert**
> Alert set_alert(set_alert_request)

Create or update a threshold alert

**Create** (no `id`): `kind`, `name`, `category`, `duration_seconds` and
at least one entry in `lines` are required. Target alerts also need
`metric_group` and `bound`. `scale` defaults to 1, `offset` to 0, and
`active` to true. A name that another alert of your organization
already uses is a 409, so a retried create does not make a duplicate.

**Update** (with `id`): fields you omit keep their current value.
`kind` cannot change. Send `reason_name: ""` to clear a state-duration
alert's reason.

`lines` and `subscriptions.emails` **add to** what the alert already
has. Lines and subscribers cannot be removed through this API. To stop
an alert, call `disable_alert` (or send `active: false`). Re-sending a
line or email that is already attached is a no-op. `auto_snooze_seconds`
and `once_per_violation` apply to every email in this request's
`subscriptions.emails`. A new subscriber without them gets 1800 seconds
and true.

References:
- `lines`: each by `id`, by `name` plus `factory`, or by `secondary_name`.
- `metric_group`: by `id` or `name`.
- `category`: by `id` or `name`. It can be one of your organization's
  categories or a built-in one.
- `reason_name` (state-duration only): must be a state reason under
  `category` on at least one line in this request's `lines`. It is
  checked whenever `reason_name` or `category` is sent, so include a
  line that defines the reason in those updates.

Everything referenced must belong to your organization. You also need
write permission on every line in `lines` and, for a target alert being
updated, on the lines it already has. A state-duration alert's existing
lines cannot be read yet, so an update to one checks only the lines in
the request.

Requires an organization admin token. A token not associated with an
organization gets a 403.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.alert import Alert
from oden.models.set_alert_request import SetAlertRequest
from oden.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.oden.app
# See configuration.py for a list of all supported configuration parameters.
configuration = oden.Configuration(
    host = "https://api.oden.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with oden.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = oden.AlertsApi(api_client)
    set_alert_request = {"kind":"state_duration","name":"Line 3 down 30 min","category":{"name":"Unplanned Downtime"},"duration_seconds":1800,"lines":[{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"}],"subscriptions":{"emails":["shift-lead@example.com"],"auto_snooze_seconds":3600,"once_per_violation":true}} # SetAlertRequest | 

    try:
        # Create or update a threshold alert
        api_response = api_instance.set_alert(set_alert_request)
        print("The response of AlertsApi->set_alert:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AlertsApi->set_alert: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_alert_request** | [**SetAlertRequest**](SetAlertRequest.md)|  | 

### Return type

[**Alert**](Alert.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The alert after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

