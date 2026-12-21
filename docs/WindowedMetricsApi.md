# oden.WindowedMetricsApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_windowed_metric**](WindowedMetricsApi.md#delete_windowed_metric) | **POST** /v2/windowed_metric/delete | Delete a windowed metric
[**search_windowed_metric_template_functions**](WindowedMetricsApi.md#search_windowed_metric_template_functions) | **POST** /v2/windowed_metric_template_function/search | List windowed metric template functions
[**search_windowed_metrics**](WindowedMetricsApi.md#search_windowed_metrics) | **POST** /v2/windowed_metric/search | Search windowed metrics on a line


# **delete_windowed_metric**
> WindowedMetric delete_windowed_metric(delete_calculated_metric_request)

Delete a windowed metric

Deletes the windowed metric `id` from `line` (both required) and returns
it as it was. A metric that is not on that line is reported as not
found. If it changed between being read and being deleted the request
fails with 409; retry it.

Requires an Oden admin token and write access to the line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.delete_calculated_metric_request import DeleteCalculatedMetricRequest
from oden.models.windowed_metric import WindowedMetric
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
    api_instance = oden.WindowedMetricsApi(api_client)
    delete_calculated_metric_request = {"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},"id":"4b8f2d1e-7c6a-4e3b-9d5f-0a1b2c3d4e5f"} # DeleteCalculatedMetricRequest | 

    try:
        # Delete a windowed metric
        api_response = api_instance.delete_windowed_metric(delete_calculated_metric_request)
        print("The response of WindowedMetricsApi->delete_windowed_metric:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WindowedMetricsApi->delete_windowed_metric: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_calculated_metric_request** | [**DeleteCalculatedMetricRequest**](DeleteCalculatedMetricRequest.md)|  | 

### Return type

[**WindowedMetric**](WindowedMetric.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The deleted windowed metric. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_windowed_metric_template_functions**
> List[WindowedMetricTemplateFunction] search_windowed_metric_template_functions(search_windowed_metric_template_functions_request)

List windowed metric template functions

Returns the template functions a windowed metric's `template_name` can
refer to, with the variables each one takes. These are global, not per
organization. Pass `name` to return only that function; omit it to list
all.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.search_windowed_metric_template_functions_request import SearchWindowedMetricTemplateFunctionsRequest
from oden.models.windowed_metric_template_function import WindowedMetricTemplateFunction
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
    api_instance = oden.WindowedMetricsApi(api_client)
    search_windowed_metric_template_functions_request = {} # SearchWindowedMetricTemplateFunctionsRequest | 

    try:
        # List windowed metric template functions
        api_response = api_instance.search_windowed_metric_template_functions(search_windowed_metric_template_functions_request)
        print("The response of WindowedMetricsApi->search_windowed_metric_template_functions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WindowedMetricsApi->search_windowed_metric_template_functions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_windowed_metric_template_functions_request** | [**SearchWindowedMetricTemplateFunctionsRequest**](SearchWindowedMetricTemplateFunctionsRequest.md)|  | 

### Return type

[**List[WindowedMetricTemplateFunction]**](WindowedMetricTemplateFunction.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching template functions. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_windowed_metrics**
> List[WindowedMetric] search_windowed_metrics(search_calculated_metrics_request)

Search windowed metrics on a line

Returns the windowed metrics defined on the machines of one `line`
(required; by `id`, or by `name` plus `factory`). Pass `name` to return
only the windowed metric with that exact name.

A windowed metric evaluates either a template function
(`template_name`, see `search_windowed_metric_template_functions`) or a
JavaScript `formula` over a sliding window of its `source_metrics`.
Windowed metrics are deprecated: existing ones can be read and deleted,
but new ones cannot be created or changed. Use OQL instead.

Requires read access to the line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.search_calculated_metrics_request import SearchCalculatedMetricsRequest
from oden.models.windowed_metric import WindowedMetric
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
    api_instance = oden.WindowedMetricsApi(api_client)
    search_calculated_metrics_request = {"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"}} # SearchCalculatedMetricsRequest | 

    try:
        # Search windowed metrics on a line
        api_response = api_instance.search_windowed_metrics(search_calculated_metrics_request)
        print("The response of WindowedMetricsApi->search_windowed_metrics:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WindowedMetricsApi->search_windowed_metrics: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_calculated_metrics_request** | [**SearchCalculatedMetricsRequest**](SearchCalculatedMetricsRequest.md)|  | 

### Return type

[**List[WindowedMetric]**](WindowedMetric.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching windowed metrics. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

