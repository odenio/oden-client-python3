# oden.TurbineApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_oql_generated_metric**](TurbineApi.md#delete_oql_generated_metric) | **POST** /v2/oql_generated_metric/delete | Delete an OQL-generated metric
[**delete_scheduled_query**](TurbineApi.md#delete_scheduled_query) | **POST** /v2/scheduled_query/delete | Delete a scheduled OQL query
[**search_oql_generated_metrics**](TurbineApi.md#search_oql_generated_metrics) | **POST** /v2/oql_generated_metric/search | Search OQL-generated metrics
[**search_scheduled_queries**](TurbineApi.md#search_scheduled_queries) | **POST** /v2/scheduled_query/search | Search scheduled OQL queries
[**search_scheduled_query_tasks**](TurbineApi.md#search_scheduled_query_tasks) | **POST** /v2/scheduled_query_task/search | Search scheduled query executions
[**set_oql_generated_metric**](TurbineApi.md#set_oql_generated_metric) | **POST** /v2/oql_generated_metric/set | Create or update an OQL-generated metric
[**set_scheduled_query**](TurbineApi.md#set_scheduled_query) | **POST** /v2/scheduled_query/set | Create or update a scheduled OQL query


# **delete_oql_generated_metric**
> OQLGeneratedMetric delete_oql_generated_metric(search_unmapped_tags_request_devices_inner)

Delete an OQL-generated metric

Deletes an OQL-generated metric by `id` (required) and returns it as it was.
It stops publishing within about a minute; values already published are
kept. Deleting an id that does not exist, or was already deleted, is a 404.
Requires an organization admin token and write access to the metric's line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.oql_generated_metric import OQLGeneratedMetric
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
    api_instance = oden.TurbineApi(api_client)
    search_unmapped_tags_request_devices_inner = {"id":"9a8b7c6d-5e4f-4a3b-2c1d-0e9f8a7b6c5d"} # SearchUnmappedTagsRequestDevicesInner | 

    try:
        # Delete an OQL-generated metric
        api_response = api_instance.delete_oql_generated_metric(search_unmapped_tags_request_devices_inner)
        print("The response of TurbineApi->delete_oql_generated_metric:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TurbineApi->delete_oql_generated_metric: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_unmapped_tags_request_devices_inner** | [**SearchUnmappedTagsRequestDevicesInner**](SearchUnmappedTagsRequestDevicesInner.md)|  | 

### Return type

[**OQLGeneratedMetric**](OQLGeneratedMetric.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The deleted OQL-generated metric. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_scheduled_query**
> ScheduledQuery delete_scheduled_query(search_unmapped_tags_request_devices_inner)

Delete a scheduled OQL query

Deletes a scheduled query by `id` (required) and returns it as it was. It
stops running within about a minute. Intervals it already wrote are kept.
Deleting an id that does not exist, or was already deleted, is a 404.
Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.scheduled_query import ScheduledQuery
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
    api_instance = oden.TurbineApi(api_client)
    search_unmapped_tags_request_devices_inner = {"id":"6f9e2d0c-8a51-4b8e-9d1f-2a3b4c5d6e7f"} # SearchUnmappedTagsRequestDevicesInner | 

    try:
        # Delete a scheduled OQL query
        api_response = api_instance.delete_scheduled_query(search_unmapped_tags_request_devices_inner)
        print("The response of TurbineApi->delete_scheduled_query:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TurbineApi->delete_scheduled_query: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_unmapped_tags_request_devices_inner** | [**SearchUnmappedTagsRequestDevicesInner**](SearchUnmappedTagsRequestDevicesInner.md)|  | 

### Return type

[**ScheduledQuery**](ScheduledQuery.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The deleted scheduled query. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_oql_generated_metrics**
> List[OQLGeneratedMetric] search_oql_generated_metrics(search_oql_generated_metrics_request)

Search OQL-generated metrics

Lists your organization's OQL-generated metrics: metrics whose values are
computed by an OQL macro on a `schedule` and published as if a machine had
reported them.

Every filter is optional and they combine with AND; send `{}` to list all.
`line` may be given by `id`, or by `name` and `factory`. Metrics on lines
you cannot read are left out.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.oql_generated_metric import OQLGeneratedMetric
from oden.models.search_oql_generated_metrics_request import SearchOqlGeneratedMetricsRequest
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
    api_instance = oden.TurbineApi(api_client)
    search_oql_generated_metrics_request = {} # SearchOqlGeneratedMetricsRequest | 

    try:
        # Search OQL-generated metrics
        api_response = api_instance.search_oql_generated_metrics(search_oql_generated_metrics_request)
        print("The response of TurbineApi->search_oql_generated_metrics:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TurbineApi->search_oql_generated_metrics: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_oql_generated_metrics_request** | [**SearchOqlGeneratedMetricsRequest**](SearchOqlGeneratedMetricsRequest.md)|  | 

### Return type

[**List[OQLGeneratedMetric]**](OQLGeneratedMetric.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching OQL-generated metrics. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_scheduled_queries**
> List[ScheduledQuery] search_scheduled_queries(search_scheduled_queries_request)

Search scheduled OQL queries

Lists your organization's scheduled OQL queries (also called Turbine queries
or detectors). Each one runs an OQL query, or an OQL macro, on a fixed
`schedule` and writes intervals of `interval_type` from the result.

Every filter is optional and they combine with AND; send `{}` to list all.
`interval_type` may be given by `id` or `name`.

The response includes the full OQL text. Use `search_scheduled_query_tasks`
to see whether recent executions failed and why.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.scheduled_query import ScheduledQuery
from oden.models.search_scheduled_queries_request import SearchScheduledQueriesRequest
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
    api_instance = oden.TurbineApi(api_client)
    search_scheduled_queries_request = {} # SearchScheduledQueriesRequest | 

    try:
        # Search scheduled OQL queries
        api_response = api_instance.search_scheduled_queries(search_scheduled_queries_request)
        print("The response of TurbineApi->search_scheduled_queries:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TurbineApi->search_scheduled_queries: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_scheduled_queries_request** | [**SearchScheduledQueriesRequest**](SearchScheduledQueriesRequest.md)|  | 

### Return type

[**List[ScheduledQuery]**](ScheduledQuery.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching scheduled queries. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_scheduled_query_tasks**
> List[ScheduledQueryTask] search_scheduled_query_tasks(search_scheduled_query_tasks_request)

Search scheduled query executions

Lists executions (tasks) of your organization's scheduled queries whose
scheduled time falls in [`start`, `end`). Use it to find out whether a
detector is failing and why: failed tasks carry the error in `metadata`.

`start` and `end` are required and at most 24 hours apart. `status`
defaults to `[failed]`. Asking for `success` requires `scheduled_query`,
since a busy organization records a successful task every few seconds.
Results are newest first and capped at 1000; narrow the window if you hit
the cap.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.scheduled_query_task import ScheduledQueryTask
from oden.models.search_scheduled_query_tasks_request import SearchScheduledQueryTasksRequest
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
    api_instance = oden.TurbineApi(api_client)
    search_scheduled_query_tasks_request = {"start":"2026-10-15T00:00:00Z","end":"2026-10-16T00:00:00Z"} # SearchScheduledQueryTasksRequest | 

    try:
        # Search scheduled query executions
        api_response = api_instance.search_scheduled_query_tasks(search_scheduled_query_tasks_request)
        print("The response of TurbineApi->search_scheduled_query_tasks:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TurbineApi->search_scheduled_query_tasks: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_scheduled_query_tasks_request** | [**SearchScheduledQueryTasksRequest**](SearchScheduledQueryTasksRequest.md)|  | 

### Return type

[**List[ScheduledQueryTask]**](ScheduledQueryTask.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching tasks, newest first. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_oql_generated_metric**
> OQLGeneratedMetric set_oql_generated_metric(oql_generated_metric)

Create or update an OQL-generated metric

**Create** (no `id`): `machine_id`, `display_name`, `macro_id` and
`column_config` are required. The metric is published on the line of
`machine_id`, under `name`, which is `display_name` in snake_case.
Defaults: `schedule` `60s`, `enabled` `true`, `display_decimals` 2,
`use_deltasum` `false`. Create is not idempotent: search by `display_name`
before retrying.

**Update** (with `id`): fields you omit keep their current value.
`variables` and `column_config`, when sent, replace the whole map. Changing
`display_name` changes `name`.

`column_config` maps metric fields to columns the macro returns: `value` is
required; `event_timestamp` is required when the macro returns more than one
row per execution (otherwise the end of the query window is used).
`variables` are static `$name` substitutions applied to the macro.
`schedule` is a duration from `60s` to `10m`.

The machine must be on a line in your organization that you can write to,
and the macro must be your organization's own or a global one. Requires an
organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.oql_generated_metric import OQLGeneratedMetric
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
    api_instance = oden.TurbineApi(api_client)
    oql_generated_metric = {"machine_id":"3d2c1b0a-9f8e-4d7c-8b6a-5f4e3d2c1b0a","display_name":"Rolling OEE","macro_id":"0b6a3a57-6d0b-4c51-9d55-0e3c1f3f1a7e","column_config":{"value":"oee"},"variables":{"$lineId":"'8a5c1b8e-3a6a-4e0e-9a3b-6f3c2a7d9e10'"},"schedule":"1m"} # OQLGeneratedMetric | 

    try:
        # Create or update an OQL-generated metric
        api_response = api_instance.set_oql_generated_metric(oql_generated_metric)
        print("The response of TurbineApi->set_oql_generated_metric:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TurbineApi->set_oql_generated_metric: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **oql_generated_metric** | [**OQLGeneratedMetric**](OQLGeneratedMetric.md)|  | 

### Return type

[**OQLGeneratedMetric**](OQLGeneratedMetric.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The OQL-generated metric after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_scheduled_query**
> ScheduledQuery set_scheduled_query(scheduled_query)

Create or update a scheduled OQL query

**Create** (no `id`): `label`, `task_type`, and exactly one of `query` or
`macro_id` are required. `interval_type` is required unless `task_type` is
`create_run_interval`, where it defaults to the built-in `RUN` type.
`schedule` defaults to `60s`, `enabled` to `true`. Create is not idempotent:
sending the same body twice creates two scheduled queries, so search by
`label` first when retrying.

**Update** (with `id`): fields you omit keep their current value. Sending
`query` switches the scheduled query to that inline OQL and clears its
macro; sending `macro_id` does the reverse. `variables`, when sent,
replaces the whole map (`{}` clears it).

**Task types and the columns the OQL must return:**
- `create_custom_interval`: line id, bucket timestamp, then a boolean "is
  breaching" (or a `metadata` JSON string) column; an optional
  `interval_name` column overrides `default_value` per interval.
  `default_value` names the interval otherwise.
- `create_run_interval`: line id, bucket timestamp, boolean column; starts and
  ends runs.
- `create_custom_interval_bulk`: named columns `line_id`, `start`, `end`,
  `interval_name`, and optionally `metadata`; writes many intervals per
  execution.

`schedule` is a Go duration such as `10s`, `1m` or `1h`. `variables` are
static `$name` substitutions applied before execution. The OQL is not
validated here; lines it reads are authorized when it runs.

The interval type must belong to your organization (the built-in `RUN` type
is allowed, and only with `create_run_interval`). A macro must be your
organization's own or a global one. Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.scheduled_query import ScheduledQuery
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
    api_instance = oden.TurbineApi(api_client)
    scheduled_query = {"label":"Low line speed","task_type":"create_custom_interval","interval_type":{"name":"Low Line Speed"},"default_value":"Low speed","schedule":"1m","query":"SELECT line.id AS line_id, bucket(1m) AS bucket, avg(metric('Line Speed')) < 10 FROM watermark() GROUP BY line_id, bucket"} # ScheduledQuery | 

    try:
        # Create or update a scheduled OQL query
        api_response = api_instance.set_scheduled_query(scheduled_query)
        print("The response of TurbineApi->set_scheduled_query:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TurbineApi->set_scheduled_query: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scheduled_query** | [**ScheduledQuery**](ScheduledQuery.md)|  | 

### Return type

[**ScheduledQuery**](ScheduledQuery.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The scheduled query after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

