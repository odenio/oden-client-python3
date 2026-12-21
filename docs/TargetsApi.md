# oden.TargetsApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**bulk_set_targets**](TargetsApi.md#bulk_set_targets) | **POST** /v2/targets/set | Create or update many metric targets at once
[**delete_target**](TargetsApi.md#delete_target) | **POST** /v2/target/delete | Delete a metric target
[**search_targets**](TargetsApi.md#search_targets) | **POST** /v2/target/search | Search metric targets
[**set_performance_target**](TargetsApi.md#set_performance_target) | **POST** /v2/performance_target/set | Create or update a line&#39;s performance (rate) target for a product
[**set_target**](TargetsApi.md#set_target) | **POST** /v2/target/set | Create or update a metric target


# **bulk_set_targets**
> List[Target] bulk_set_targets(bulk_set_targets_request)

Create or update many metric targets at once

Create or update up to 500 Targets in one request. Each item in `targets` takes the same fields as
`target/set` (`line`, `metric_group`, `product`, `target_value`, `lsl`, `usl`, all required), and an
existing target for the same line, metric group, and product is updated in place.

The request is **all-or-nothing**: every item is resolved and checked before anything is written, and the
writes run in one transaction. If any item is invalid, refers to something that does not exist, or is on
a line the caller cannot write, the request fails with that item's error, the error message names the
item's index, and no target is changed.

Unlike `target/set`, this endpoint never creates products: every `product` must already exist. A product
that is not yet mapped to the item's line is mapped to it as a side effect of setting the target.

Requires an organization admin with write access to every line in the request. Each item's metric group
and product must belong to the same organization as its line.

The response lists the resulting targets in request order.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.bulk_set_targets_request import BulkSetTargetsRequest
from oden.models.target import Target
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
    api_instance = oden.TargetsApi(api_client)
    bulk_set_targets_request = {"targets":[{"line":{"id":"0012ab4d-1234-123a-8c76-6ea2344be6df"},"metric_group":{"name":"Line Speed"},"product":{"name":"PRODUCT-A"},"lsl":90,"target_value":100,"usl":110},{"line":{"id":"0012ab4d-1234-123a-8c76-6ea2344be6df"},"metric_group":{"name":"Line Speed"},"product":{"name":"PRODUCT-B"},"lsl":45,"target_value":50,"usl":55}]} # BulkSetTargetsRequest | 

    try:
        # Create or update many metric targets at once
        api_response = api_instance.bulk_set_targets(bulk_set_targets_request)
        print("The response of TargetsApi->bulk_set_targets:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TargetsApi->bulk_set_targets: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **bulk_set_targets_request** | [**BulkSetTargetsRequest**](BulkSetTargetsRequest.md)|  | 

### Return type

[**List[Target]**](Target.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The resulting targets, in request order. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_target**
> Target delete_target(target)

Delete a metric target

Delete the Target for one `line`, `metric_group`, and `product`. All three are required, and each may be
identified the same way as in `target/set` (any unique identifier from its `search` endpoint).
`target_value`, `lsl`, `usl`, and `match` are ignored.

- The product, its mapping to the line, and the metric group are not changed.
- Fails with 404 if any of the three does not exist in the line's organization, or if no target is set
  for that combination. Deleting an already-deleted target therefore returns 404.

Requires an organization admin with write access to the line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.target import Target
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
    api_instance = oden.TargetsApi(api_client)
    target = {"line":{"id":"0012ab4d-1234-123a-8c76-6ea2344be6df"},"metric_group":{"name":"metric group name"},"product":{"id":"0012ab4d-1234-123a-8c76-6ea2344be6df"}} # Target | 

    try:
        # Delete a metric target
        api_response = api_instance.delete_target(target)
        print("The response of TargetsApi->delete_target:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TargetsApi->delete_target: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **target** | [**Target**](Target.md)|  | 

### Return type

[**Target**](Target.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The deleted target. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_targets**
> List[Target] search_targets(target)

Search metric targets

Search for a Target by `line`, `metric_group`, and `product`. For each of these inputs, any of
their unique indentifiers (as described in their `search` endpoint) may be used. See examples.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.target import Target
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
    api_instance = oden.TargetsApi(api_client)
    target = {"line":{"id":"0012ab4d-1234-123a-8c76-6ea2344be6df"},"metric_group":{"name":"metric group name"},"product":{"id":"0012ab4d-1234-123a-8c76-6ea2344be6df"}} # Target | 

    try:
        # Search metric targets
        api_response = api_instance.search_targets(target)
        print("The response of TargetsApi->search_targets:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TargetsApi->search_targets: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **target** | [**Target**](Target.md)|  | 

### Return type

[**List[Target]**](Target.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of targets. |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**404** | Entity not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_performance_target**
> Target set_performance_target(set_performance_target_request)

Create or update a line's performance (rate) target for a product

Create or update the Target for a product on the metric group a line uses for performance (its rate
metric, the metric group labelled `performance` with the highest priority on that line). Use this when
you know the target rate but not which metric group the line uses for it; otherwise use `target/set`.

- `line`, `product`, and `target_value` are required.
- `lsl` defaults to 90% of `target_value` and `usl` to 110% of it. After defaults are applied,
  `lsl <= target_value <= usl` must hold (so a negative `target_value` needs explicit limits).
- The product must already exist. A product that is not yet mapped to the line is mapped to it as a
  side effect.
- Fails with 404 if the line has no performance metric group.
- Setting the same values again changes nothing.

Requires an organization admin with write access to the line. The product must belong to the line's
organization.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.set_performance_target_request import SetPerformanceTargetRequest
from oden.models.target import Target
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
    api_instance = oden.TargetsApi(api_client)
    set_performance_target_request = {"line":{"id":"0012ab4d-1234-123a-8c76-6ea2344be6df"},"product":{"name":"PRODUCT-A"},"target_value":120} # SetPerformanceTargetRequest | 

    try:
        # Create or update a line's performance (rate) target for a product
        api_response = api_instance.set_performance_target(set_performance_target_request)
        print("The response of TargetsApi->set_performance_target:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TargetsApi->set_performance_target: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_performance_target_request** | [**SetPerformanceTargetRequest**](SetPerformanceTargetRequest.md)|  | 

### Return type

[**Target**](Target.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The resulting target, including the performance metric group it was set on. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_target**
> Target set_target(target)

Create or update a metric target

Create or update a Target.

First the endpoint will search for a Target by `metric_group`, `product`, and `line`:
- If the target does not exist a new target is created.
- If the product or its mapping to the given line does not exist, they will be created.
- If a target exists but with different parameters, it will be updated.
- If the target exists with all the same parameters nothing is done.

`line`, `metric_group`, `product`, `target_value`, `lsl`, and `usl` are all required.

Requires an organization admin with write access to the line. The line, metric group, and product must
all belong to the line's organization (the caller's organization unless the caller is an Oden admin). The
product and mapping that may be created are created in that organization, on that line only.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.target import Target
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
    api_instance = oden.TargetsApi(api_client)
    target = {"line":{"id":"0012ab4d-1234-123a-8c76-6ea2344be6df"},"metric_group":{"name":"metric group name"},"product":{"id":"0012ab4d-1234-123a-8c76-6ea2344be6df"},"lsl":100.0,"target_value":200,"usl":300.55} # Target | 

    try:
        # Create or update a metric target
        api_response = api_instance.set_target(target)
        print("The response of TargetsApi->set_target:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TargetsApi->set_target: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **target** | [**Target**](Target.md)|  | 

### Return type

[**Target**](Target.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Updated target. |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**404** | Entity not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

