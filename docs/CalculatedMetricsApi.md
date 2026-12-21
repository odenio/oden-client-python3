# oden.CalculatedMetricsApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_calculated_metric**](CalculatedMetricsApi.md#delete_calculated_metric) | **POST** /v2/calculated_metric/delete | Delete a calculated metric
[**search_calculated_metrics**](CalculatedMetricsApi.md#search_calculated_metrics) | **POST** /v2/calculated_metric/search | Search calculated metrics on a line
[**set_calculated_metric**](CalculatedMetricsApi.md#set_calculated_metric) | **POST** /v2/calculated_metric/set | Create or update a calculated metric


# **delete_calculated_metric**
> CalculatedMetric delete_calculated_metric(delete_calculated_metric_request)

Delete a calculated metric

Deletes the calculated metric `id` from `line` (both required) and
returns it as it was. A metric that is not on that line is reported as
not found.

Requires an Oden admin token and write access to the line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.calculated_metric import CalculatedMetric
from oden.models.delete_calculated_metric_request import DeleteCalculatedMetricRequest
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
    api_instance = oden.CalculatedMetricsApi(api_client)
    delete_calculated_metric_request = {"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},"id":"9a0e6f63-1f4b-4c38-8f0e-5d6b1c2a7e44"} # DeleteCalculatedMetricRequest | 

    try:
        # Delete a calculated metric
        api_response = api_instance.delete_calculated_metric(delete_calculated_metric_request)
        print("The response of CalculatedMetricsApi->delete_calculated_metric:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CalculatedMetricsApi->delete_calculated_metric: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_calculated_metric_request** | [**DeleteCalculatedMetricRequest**](DeleteCalculatedMetricRequest.md)|  | 

### Return type

[**CalculatedMetric**](CalculatedMetric.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The deleted calculated metric. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_calculated_metrics**
> List[CalculatedMetric] search_calculated_metrics(search_calculated_metrics_request)

Search calculated metrics on a line

Returns the calculated metrics defined on the machines of one `line`
(required; by `id`, or by `name` plus `factory`). Pass `name` to return
only the calculated metric with that exact name.

A calculated metric evaluates `formula` over its `components`; each
component binds a formula variable (`variable_name`) to a metric
(`metric_name`) on a machine of the same line.

Requires read access to the line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.calculated_metric import CalculatedMetric
from oden.models.search_calculated_metrics_request import SearchCalculatedMetricsRequest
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
    api_instance = oden.CalculatedMetricsApi(api_client)
    search_calculated_metrics_request = {"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"}} # SearchCalculatedMetricsRequest | 

    try:
        # Search calculated metrics on a line
        api_response = api_instance.search_calculated_metrics(search_calculated_metrics_request)
        print("The response of CalculatedMetricsApi->search_calculated_metrics:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CalculatedMetricsApi->search_calculated_metrics: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_calculated_metrics_request** | [**SearchCalculatedMetricsRequest**](SearchCalculatedMetricsRequest.md)|  | 

### Return type

[**List[CalculatedMetric]**](CalculatedMetric.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching calculated metrics. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_calculated_metric**
> CalculatedMetric set_calculated_metric(set_calculated_metric_request)

Create or update a calculated metric

`line` is always required, and every machine and metric the request
names must be on that line.

**Create** (no `id`): `machine`, `name`, `formula` and `components` are
required. `name` must not already be used by a metric on that machine
(409 otherwise; pass the existing metric's `id` to update it instead).

**Update** (with `id`): the calculated metric must be on `line`. Fields
you omit keep their current value; `components`, when given, replaces
the whole list. `machine` may be omitted, and if given must be the
metric's current machine (calculated metrics cannot be moved).

Each component binds `variable_name` (as used in `formula`) to the
metric `metric_name` on `machine`, which defaults to the calculated
metric's own machine. Variable names must be unique, there may be at
most 30 components, and `formula` may be at most 512 bytes.
Historical values are not backfilled.

Requires an Oden admin token and write access to the line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.calculated_metric import CalculatedMetric
from oden.models.set_calculated_metric_request import SetCalculatedMetricRequest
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
    api_instance = oden.CalculatedMetricsApi(api_client)
    set_calculated_metric_request = {"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},"machine":{"name":"Extruder"},"name":"scrap_pct","display_name":"Scrap %","unit_id":12,"formula":"scrap / (scrap + good) * 100","components":[{"variable_name":"scrap","metric_name":"scrap_count"},{"variable_name":"good","metric_name":"good_count"}]} # SetCalculatedMetricRequest | 

    try:
        # Create or update a calculated metric
        api_response = api_instance.set_calculated_metric(set_calculated_metric_request)
        print("The response of CalculatedMetricsApi->set_calculated_metric:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CalculatedMetricsApi->set_calculated_metric: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_calculated_metric_request** | [**SetCalculatedMetricRequest**](SetCalculatedMetricRequest.md)|  | 

### Return type

[**CalculatedMetric**](CalculatedMetric.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The calculated metric after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

