# oden.MetricsApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_metrics**](MetricsApi.md#delete_metrics) | **POST** /v2/metrics/delete | Delete raw metrics from a line
[**search_metrics**](MetricsApi.md#search_metrics) | **POST** /v2/metrics/search | Search metrics on a line
[**search_unmapped_tags**](MetricsApi.md#search_unmapped_tags) | **POST** /v2/unmapped_tag/search | Search the unmapped tags devices are streaming
[**set_metrics**](MetricsApi.md#set_metrics) | **POST** /v2/metrics/set | Create or update raw metrics on a line


# **delete_metrics**
> List[Metric] delete_metrics(delete_metrics_request)

Delete raw metrics from a line

Deletes up to 200 raw metrics, given by `ids`, that are on `line`
(required; by `id`, or by `name` plus `factory`), in one transaction.
Deleting also removes the metrics' metric group and interval type
mappings and their replay-line copies. Deleted metrics stop appearing in
`search_metrics`; their history is kept. To stop reading a tag but keep
it, use `set_metrics` with `disabled: true` instead.

Every id must be a raw metric currently on `line` (disabled metrics
included), otherwise nothing is deleted and the response is 404 (unknown
id, or a metric on another line) or 400 (a calculated, windowed or other
non-raw metric). Requires an organization admin token and write access to
`line`. Returns the metrics as they were before deletion.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.delete_metrics_request import DeleteMetricsRequest
from oden.models.metric import Metric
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
    api_instance = oden.MetricsApi(api_client)
    delete_metrics_request = {"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},"ids":["6a1b3c4d-5e6f-4a1b-8c2d-3e4f5a6b7c8d","7b2c4d5e-6f7a-4b2c-9d3e-4f5a6b7c8d9e"]} # DeleteMetricsRequest | 

    try:
        # Delete raw metrics from a line
        api_response = api_instance.delete_metrics(delete_metrics_request)
        print("The response of MetricsApi->delete_metrics:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MetricsApi->delete_metrics: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_metrics_request** | [**DeleteMetricsRequest**](DeleteMetricsRequest.md)|  | 

### Return type

[**List[Metric]**](Metric.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The deleted metrics, in request order. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_metrics**
> List[Metric] search_metrics(search_metrics_request)

Search metrics on a line

Returns the metrics (tags) on one `line` (required; by `id`, or by `name`
plus `factory`). Every kind of metric on the line is listed (raw tags,
calculated, windowed, predictive, recommendation and OQL-generated), each
with its `kind`; only `raw` metrics can be written with `set_metrics`.
Disabled metrics are included with `disabled: true`; deleted metrics are
not. Metrics on a machine with no device are not listed.

Optional filters, combined with AND:
- `id`: one metric
- `name`: exact tag name (the key the device sends)
- `display_name`: exact display name
- `machine`: a machine on the line, by `id` or `name`
- `metric_group`: metrics mapped to this metric group (by `id` or `name`)

Requires read access to the line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.metric import Metric
from oden.models.search_metrics_request import SearchMetricsRequest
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
    api_instance = oden.MetricsApi(api_client)
    search_metrics_request = {"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"}} # SearchMetricsRequest | 

    try:
        # Search metrics on a line
        api_response = api_instance.search_metrics(search_metrics_request)
        print("The response of MetricsApi->search_metrics:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MetricsApi->search_metrics: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_metrics_request** | [**SearchMetricsRequest**](SearchMetricsRequest.md)|  | 

### Return type

[**List[Metric]**](Metric.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching metrics. An empty list when nothing matches. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_unmapped_tags**
> List[DeviceTags] search_unmapped_tags(search_unmapped_tags_request)

Search the unmapped tags devices are streaming

Lists, per device, the tags the device is currently streaming that are
not mapped to any metric, so you can see which data is arriving but not
yet usable. Read-only.

Scope the search with `factory` (by `id`, `name` or `secondary_name`;
every device in that factory), `devices` (by `id`), or both (only the
listed devices, each of which must be in `factory`). At least one is
required; there is no organization-wide search. At most 100 devices can
be searched per request, so a factory with more devices must be searched
`devices` at a time (device ids are in each result and in the platform's
device settings).

Tags are read from one telemetry message each device sent during the
current clock hour (UTC); every message carries the device's full tag
set. A device that has sent nothing this
hour has `has_recent_message: false` and no `unmapped_tags`, which does
not mean all of its tags are mapped. Tags that stopped streaming are not
reported. A tag counts as mapped when an active metric on the device
names it in its protocol config.

Any member of the organization with read access to the device's factory
may call this. Every device and the factory must belong to your
organization. This endpoint is rate limited separately from the rest of
the API; on 429, wait and retry.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.device_tags import DeviceTags
from oden.models.search_unmapped_tags_request import SearchUnmappedTagsRequest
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
    api_instance = oden.MetricsApi(api_client)
    search_unmapped_tags_request = {"factory":{"name":"Factory A"}} # SearchUnmappedTagsRequest | 

    try:
        # Search the unmapped tags devices are streaming
        api_response = api_instance.search_unmapped_tags(search_unmapped_tags_request)
        print("The response of MetricsApi->search_unmapped_tags:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MetricsApi->search_unmapped_tags: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_unmapped_tags_request** | [**SearchUnmappedTagsRequest**](SearchUnmappedTagsRequest.md)|  | 

### Return type

[**List[DeviceTags]**](DeviceTags.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One entry per device searched, ordered by device display name then id. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**429** | Too many requests |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_metrics**
> List[Metric] set_metrics(set_metrics_request)

Create or update raw metrics on a line

Creates or updates up to 200 raw metrics (tags) that end up on `line`
(required; by `id`, or by `name` plus `factory`). Each entry in `metrics`
is resolved like this:

- With `id`: updates that metric. Fields left out keep their current
  value. `name` (the tag key) cannot be changed; if given it must match.
  Without `machine` the metric stays on its machine, which must already be
  on `line`. With `machine` the metric moves to that machine, which must be
  on `line`; a metric can only move between lines of the same organization.
- Without `id`: `machine` and `name` are required. If a raw metric with
  that `name` already exists on that machine it is updated as above;
  otherwise a new metric is created. Defaults on create: `display_name` =
  `name`, `visible` true, `use_deltasum` false, `disabled` false, no unit.

Field notes:
- `machine` (by `id` or `name`) must be a machine on `line` that has a device.
- `unit` is a unit name such as `kilogram`, `meter`, `Celsius` or
  `parts per minute` (as shown in `unit.name` by `search_metrics`); `""`
  clears it. The unit of a metric that is mapped to a metric group cannot be
  changed here, because it must match the group's kind of quantity.
- `protocol_config` is the device-specific tag configuration (for example
  `{"tag": "ns=2;s=Zone4"}`); when given it replaces the whole config.
- `type` says what the tag stream carries: `metric` (a numeric
  timeseries), `product` (the running product's name), `batch` (the
  running batch id) or `interval` (interval boundaries). It is stored as
  `protocol_config.type` and overrides a `type` given inside
  `protocol_config`. A line can have only one enabled `product` metric and
  one enabled `batch` metric.
- `disabled: true` stops the metric from being read without deleting it.

Entries are written one at a time after all of them have been validated,
so a failure part way leaves earlier entries written. Sending the same
request again is safe: entries without `id` find the metric created the
first time by machine and name. This endpoint does not push the new
configuration to the edge device; that happens on the device's next
configuration refresh.

Requires an organization admin token and write access to `line` and to
the current line of every updated metric. The response has one entry per
request entry, in request order.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.metric import Metric
from oden.models.set_metrics_request import SetMetricsRequest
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
    api_instance = oden.MetricsApi(api_client)
    set_metrics_request = {"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},"metrics":[{"machine":{"name":"Extruder"},"name":"temp-zone-4","display_name":"Temp Zone 4","unit":"Celsius","type":"metric","protocol_config":{"tag":"ns=2;s=Zone4"}},{"machine":{"name":"Extruder"},"name":"product-code","display_name":"Product","type":"product","protocol_config":{"tag":"ns=2;s=Product"}}]} # SetMetricsRequest | 

    try:
        # Create or update raw metrics on a line
        api_response = api_instance.set_metrics(set_metrics_request)
        print("The response of MetricsApi->set_metrics:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MetricsApi->set_metrics: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_metrics_request** | [**SetMetricsRequest**](SetMetricsRequest.md)|  | 

### Return type

[**List[Metric]**](Metric.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The written metrics, one per request entry, in request order. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

