# oden.IntervalsApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**bulk_delete_intervals**](IntervalsApi.md#bulk_delete_intervals) | **POST** /v2/intervals/delete | Delete intervals in a time range
[**bulk_set_intervals**](IntervalsApi.md#bulk_set_intervals) | **POST** /v2/intervals/set | Create a set of intervals
[**bulk_update_intervals**](IntervalsApi.md#bulk_update_intervals) | **POST** /v2/intervals/update | Update a set of intervals
[**delete_interval**](IntervalsApi.md#delete_interval) | **POST** /v2/interval/delete | Delete an interval
[**delete_interval_type**](IntervalsApi.md#delete_interval_type) | **POST** /v2/interval_type/delete | Delete a custom interval type
[**delete_metric_interval_type_mapping**](IntervalsApi.md#delete_metric_interval_type_mapping) | **POST** /v2/metric_interval_type_mapping/delete | Unmap a metric from its custom interval type
[**search_interval_type_line_workflows**](IntervalsApi.md#search_interval_type_line_workflows) | **POST** /v2/interval_type_line_workflows/search | Search per-line workflows of custom interval types
[**search_interval_types**](IntervalsApi.md#search_interval_types) | **POST** /v2/interval_type/search | Search interval types
[**search_intervals**](IntervalsApi.md#search_intervals) | **POST** /v2/interval/search | Search intervals on a line
[**search_metric_interval_type_mappings**](IntervalsApi.md#search_metric_interval_type_mappings) | **POST** /v2/metric_interval_type_mapping/search | Search metric to custom interval type mappings
[**set_interval**](IntervalsApi.md#set_interval) | **POST** /v2/interval/set | Create or update an interval
[**set_interval_type**](IntervalsApi.md#set_interval_type) | **POST** /v2/interval_type/set | Create or update a custom interval type
[**set_interval_type_line_workflows**](IntervalsApi.md#set_interval_type_line_workflows) | **POST** /v2/interval_type_line_workflows/set | Set per-line workflows of a custom interval type
[**set_metric_interval_type_mapping**](IntervalsApi.md#set_metric_interval_type_mapping) | **POST** /v2/metric_interval_type_mapping/set | Map a metric to a custom interval type
[**update_interval**](IntervalsApi.md#update_interval) | **POST** /v2/interval/update | Update an interval


# **bulk_delete_intervals**
> BulkDeleteIntervals200Response bulk_delete_intervals(interval_bulk_delete)

Delete intervals in a time range

Delete a group of intervals by a single `type` and a single `line`, between `start_time` and `end_time`. Returns a list of intervals that were not deleted, and the number of intervals deleted.

Limitations:
- Cannot exceed 15,000 intervals per request, or 30 days worth of data.
- Currently does not support "batch" or "run" interval types.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.bulk_delete_intervals200_response import BulkDeleteIntervals200Response
from oden.models.interval_bulk_delete import IntervalBulkDelete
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
    api_instance = oden.IntervalsApi(api_client)
    interval_bulk_delete = {"line":{"name":"Line 01","factory":{"name":"Factory A"}},"type":{"name":"operator id"},"start_time":"2021-04-04T08:00:04Z","end_time":"2021-04-10T08:00:04Z"} # IntervalBulkDelete | 

    try:
        # Delete intervals in a time range
        api_response = api_instance.bulk_delete_intervals(interval_bulk_delete)
        print("The response of IntervalsApi->bulk_delete_intervals:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->bulk_delete_intervals: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **interval_bulk_delete** | [**IntervalBulkDelete**](IntervalBulkDelete.md)|  | 

### Return type

[**BulkDeleteIntervals200Response**](BulkDeleteIntervals200Response.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list containing any intervals found but not deleted. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **bulk_set_intervals**
> List[str] bulk_set_intervals(interval_bulk_create)

Create a set of intervals

Create (does not update) a group of intervals of one `type` on one `line`, for example to backfill
history. Line and type are given once at the top level, not in each interval. Requires an
organization admin and write access to the line. Returns the ids of the created intervals.

Works for custom interval types and for the built-in `RUN`, `STATE` and `BATCH` types. Built-in
intervals get the same metadata handling as `set_interval`:
- `RUN`: `metadata.product` (id or name) is required. The product is mapped to the line if it is not
  already (a product given by name that does not exist yet is created). An optional
  `metadata.target` (`metric_group`, `lsl`, `target_value`, `usl`) is upserted as the product's
  target on the line, applied in start time order. `name` is the run (work order) name.
- `STATE`: `metadata.category` (id or name) is required; `metadata.reason` (id or name, on this line
  and in that category) and `metadata.comment` are optional.
- `BATCH`: `name` is the batch value.
Product, mapping and target changes are only kept if the intervals are created.

Rules:
- At most 2500 intervals per request.
- Custom intervals never write over existing intervals.
- Built-in intervals may land inside one existing interval of the same type, which is cut short
  (and resumed after the batch) to make room. A batch that overlaps more than one existing interval,
  or one that starts inside the batch, is rejected as a whole.
- Custom intervals need both `start_time` and `end_time`.
- Built-in intervals are contiguous: each needs `start_time`, and `end_time` may be omitted (it is
  the next interval's `start_time`). An `end_time` that is given must equal the next interval's
  `start_time`, with no gaps or overlaps. Omitting `end_time` on the last interval leaves it open-ended.
  The last `STATE` must be open-ended unless an existing state continues after it.
- Not idempotent: before re-sending a batch that may already have been written, search for it with
  `search_intervals`.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.interval_bulk_create import IntervalBulkCreate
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
    api_instance = oden.IntervalsApi(api_client)
    interval_bulk_create = {"type":{"name":"operator id"},"line":{"name":"Line 01","factory":{"name":"Factory A"}},"intervals":[{"start_time":"2021-04-04T08:00:04Z","end_time":"2021-04-04T08:30:04Z","name":"Example Value"},{"start_time":"2021-04-04T09:00:04Z","end_time":"2021-04-04T09:30:04Z","name":"Example Value 2"}]} # IntervalBulkCreate | 

    try:
        # Create a set of intervals
        api_response = api_instance.bulk_set_intervals(interval_bulk_create)
        print("The response of IntervalsApi->bulk_set_intervals:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->bulk_set_intervals: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **interval_bulk_create** | [**IntervalBulkCreate**](IntervalBulkCreate.md)|  | 

### Return type

**List[str]**

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of created interval IDs. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **bulk_update_intervals**
> BulkUpdateIntervals200Response bulk_update_intervals(interval_bulk_update)

Update a set of intervals

Update multiple existing intervals. This endpoint only updates intervals and will not create new ones.

Each interval in the `intervals` array must include an `id` that references an existing interval.

Updatable fields for each interval:
- `name`: Update the interval name
- `start_time`: Modify the start time
- `end_time`: Modify the end time
- `metadata`: Update metadata (product, target, category, reason, etc.)

The endpoint will attempt to update all intervals and return information about successes and failures:
- Successfully updated intervals are returned in the response
- Failed intervals are listed with their IDs and error reasons

Limitations:
- Cannot exceed 2500 intervals per request
- All intervals must be of the same `type` and on the same `line`

**Note:** Interval IDs must be obtained from either:
- The response when creating intervals via `/v2/interval/set` or `/v2/intervals/set`
- Searching for intervals via `/v2/interval/search`


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.bulk_update_intervals200_response import BulkUpdateIntervals200Response
from oden.models.interval_bulk_update import IntervalBulkUpdate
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
    api_instance = oden.IntervalsApi(api_client)
    interval_bulk_update = {"type":{"name":"operator id"},"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},"intervals":[{"id":"1809d88adf0","name":"updated_operator_1","start_time":"2021-04-04T08:00:04Z","end_time":"2021-04-04T08:30:04Z"},{"id":"1809d88adf1","name":"updated_operator_2","start_time":"2021-04-04T09:00:04Z","end_time":"2021-04-04T09:30:04Z"}]} # IntervalBulkUpdate | 

    try:
        # Update a set of intervals
        api_response = api_instance.bulk_update_intervals(interval_bulk_update)
        print("The response of IntervalsApi->bulk_update_intervals:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->bulk_update_intervals: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **interval_bulk_update** | [**IntervalBulkUpdate**](IntervalBulkUpdate.md)|  | 

### Return type

[**BulkUpdateIntervals200Response**](BulkUpdateIntervals200Response.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Response containing successfully updated intervals and any failures that occurred. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_interval**
> List[Interval] delete_interval(interval)

Delete an interval

Delete an interval by `type`, `line`, and `id`

**Note:** The `id` must be obtained from either:
- The response when creating an interval via `/v2/interval/set`
- Searching for intervals via `/v2/interval/search`

The examples below use placeholder IDs - replace with actual IDs from your system.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.interval import Interval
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
    api_instance = oden.IntervalsApi(api_client)
    interval = {"id":"<REPLACE_WITH_ACTUAL_RUN_UUID>","line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},"type":{"name":"RUN"}} # Interval | 

    try:
        # Delete an interval
        api_response = api_instance.delete_interval(interval)
        print("The response of IntervalsApi->delete_interval:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->delete_interval: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **interval** | [**Interval**](Interval.md)|  | 

### Return type

[**List[Interval]**](Interval.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list containing the deleted interval. |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**404** | Entity not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_interval_type**
> IntervalType delete_interval_type(interval_type)

Delete a custom interval type

Delete an existing custom Interval Type. `id` is required. Built-in types (RUN, BATCH, STATE) cannot be deleted.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.interval_type import IntervalType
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
    api_instance = oden.IntervalsApi(api_client)
    interval_type = {"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"} # IntervalType | 

    try:
        # Delete a custom interval type
        api_response = api_instance.delete_interval_type(interval_type)
        print("The response of IntervalsApi->delete_interval_type:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->delete_interval_type: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **interval_type** | [**IntervalType**](IntervalType.md)|  | 

### Return type

[**IntervalType**](IntervalType.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The deleted interval type. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_metric_interval_type_mapping**
> MetricIntervalTypeMapping delete_metric_interval_type_mapping(delete_metric_interval_type_mapping_request)

Unmap a metric from its custom interval type

Stop a metric from feeding its custom interval type. `metric_id` is required; returns 404 if the metric
has no mapping.

If no other metric on the same line still feeds that type, the type's workflow on the line is removed
too (it would no longer produce intervals); otherwise it is kept. The response's `workflow_type` is the
workflow left on the line (`NONE` when removed). Requires an organization admin and write permission on
the metric's line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.delete_metric_interval_type_mapping_request import DeleteMetricIntervalTypeMappingRequest
from oden.models.metric_interval_type_mapping import MetricIntervalTypeMapping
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
    api_instance = oden.IntervalsApi(api_client)
    delete_metric_interval_type_mapping_request = {"metric_id":"9a1c7e0e-3f55-4b8e-9d6f-2c4b8f1e7a20"} # DeleteMetricIntervalTypeMappingRequest | 

    try:
        # Unmap a metric from its custom interval type
        api_response = api_instance.delete_metric_interval_type_mapping(delete_metric_interval_type_mapping_request)
        print("The response of IntervalsApi->delete_metric_interval_type_mapping:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->delete_metric_interval_type_mapping: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_metric_interval_type_mapping_request** | [**DeleteMetricIntervalTypeMappingRequest**](DeleteMetricIntervalTypeMappingRequest.md)|  | 

### Return type

[**MetricIntervalTypeMapping**](MetricIntervalTypeMapping.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The removed mapping. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_interval_type_line_workflows**
> List[IntervalTypeLineWorkflow] search_interval_type_line_workflows(search_interval_type_line_workflows_request)

Search per-line workflows of custom interval types

List the per-line workflow (`AUTO`, `MANUAL`, or `OFF`) configured for custom interval types.

Scope the search with either `lines` (one or more lines, by id or by name plus factory) or `factory`
(every line in that factory). One of the two is required. Add `interval_type` (id or name, as returned
by `search_interval_types`) to only return workflows of that type.

Only lines that have a workflow configured are returned; a line with no entry has no workflow for that
type. Built-in interval types (RUN, BATCH, STATE) do not use these workflows and are rejected as a filter.

Requires read permission on every requested line (or on the factory).


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.interval_type_line_workflow import IntervalTypeLineWorkflow
from oden.models.search_interval_type_line_workflows_request import SearchIntervalTypeLineWorkflowsRequest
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
    api_instance = oden.IntervalsApi(api_client)
    search_interval_type_line_workflows_request = {"interval_type":{"name":"scrap"},"lines":[{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"}]} # SearchIntervalTypeLineWorkflowsRequest | 

    try:
        # Search per-line workflows of custom interval types
        api_response = api_instance.search_interval_type_line_workflows(search_interval_type_line_workflows_request)
        print("The response of IntervalsApi->search_interval_type_line_workflows:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->search_interval_type_line_workflows: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_interval_type_line_workflows_request** | [**SearchIntervalTypeLineWorkflowsRequest**](SearchIntervalTypeLineWorkflowsRequest.md)|  | 

### Return type

[**List[IntervalTypeLineWorkflow]**](IntervalTypeLineWorkflow.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The configured workflows. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_interval_types**
> List[IntervalType] search_interval_types(interval_type)

Search interval types

Search for Interval Types by `name`, `id`, or just `match: all` to return all Interval Types associated with the your organization.
Basic Interval Types -- `RUN`, `BATCH`, and `STATE` -- are dedicated interval types that come out-of-the-box with Oden.
Custom Interval Types may be created by users.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.interval_type import IntervalType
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
    api_instance = oden.IntervalsApi(api_client)
    interval_type = {"match":"all"} # IntervalType | 

    try:
        # Search interval types
        api_response = api_instance.search_interval_types(interval_type)
        print("The response of IntervalsApi->search_interval_types:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->search_interval_types: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **interval_type** | [**IntervalType**](IntervalType.md)|  | 

### Return type

[**List[IntervalType]**](IntervalType.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful response |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**404** | Entity not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_intervals**
> List[Interval] search_intervals(interval)

Search intervals on a line

Searches for intervals by `type`, `line` and other optional parameters:

- `id` (for a specific Interval)
- `match: unique` or omit

OR

- `match : last` for the most recent Interval of the given type on the given line

OR

- `start_time` and `end_time` (for a range of Intervals over a period of time)
- `match: all` for more than one result

OR

- match all intervals for all lines in a given factory

AND/OR

- `name` (only for Intervals with a matching name)


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.interval import Interval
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
    api_instance = oden.IntervalsApi(api_client)
    interval = {"type":{"name":"STATE"},"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},"start_time":"2021-04-04T08:00:04Z","end_time":"2021-04-10T08:00:04Z","match":"all"} # Interval | 

    try:
        # Search intervals on a line
        api_response = api_instance.search_intervals(interval)
        print("The response of IntervalsApi->search_intervals:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->search_intervals: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **interval** | [**Interval**](Interval.md)|  | 

### Return type

[**List[Interval]**](Interval.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of intervals. |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**404** | Entity not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_metric_interval_type_mappings**
> List[MetricIntervalTypeMapping] search_metric_interval_type_mappings(search_metric_interval_type_mappings_request)

Search metric to custom interval type mappings

List the metrics that feed custom interval types. A mapped metric's values become intervals of the
mapped type on the metric's line (when the type's workflow on that line is `AUTO`).

Scope the search with `metric_id`, `lines`, or `factory`; at least one is required. Add `interval_type`
(id or name) to only return mappings to that type. Each result includes the type's current workflow on
the metric's line (`NONE` if there is none, in which case the mapping produces no intervals).

Requires read permission on the lines (or factory) searched.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.metric_interval_type_mapping import MetricIntervalTypeMapping
from oden.models.search_metric_interval_type_mappings_request import SearchMetricIntervalTypeMappingsRequest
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
    api_instance = oden.IntervalsApi(api_client)
    search_metric_interval_type_mappings_request = {"metric_id":"9a1c7e0e-3f55-4b8e-9d6f-2c4b8f1e7a20"} # SearchMetricIntervalTypeMappingsRequest | 

    try:
        # Search metric to custom interval type mappings
        api_response = api_instance.search_metric_interval_type_mappings(search_metric_interval_type_mappings_request)
        print("The response of IntervalsApi->search_metric_interval_type_mappings:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->search_metric_interval_type_mappings: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_metric_interval_type_mappings_request** | [**SearchMetricIntervalTypeMappingsRequest**](SearchMetricIntervalTypeMappingsRequest.md)|  | 

### Return type

[**List[MetricIntervalTypeMapping]**](MetricIntervalTypeMapping.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching mappings. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_interval**
> List[Interval] set_interval(interval)

Create or update an interval

Create or update an Interval.

Must include `line` and `type`. `match` must be omitted, `unique` or `last`

 - If `id` is not supplied, a new Interval will be created.

 - If `id` is supplied, existing Interval will be updated. This interval's start time can be modified using `start_time` field.

To update a specific interval supply the `id` of that interval.

If the interval exists with all the same parameters nothing is done.

To update the most recent Interval of a given `type` on a `line` one may use `match: last` and omit `id`

For `RUN` type: if `product` and/or `product_mapping` does not exist a new one will be created. Further a `target`
may be set by adding a `target` to the metadata field. The `line` and `product` for this target will be the same as the interval.

Please see examples for more specific information.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.interval import Interval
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
    api_instance = oden.IntervalsApi(api_client)
    interval = {"type":{"name":"RUN"},"name":"example_run","line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c","name":"Line 01","factory":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c","name":"Factory A"}},"start_time":"2021-04-04T08:00:04Z","metadata":{"product":{"name":"Example Product"}}} # Interval | 

    try:
        # Create or update an interval
        api_response = api_instance.set_interval(interval)
        print("The response of IntervalsApi->set_interval:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->set_interval: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **interval** | [**Interval**](Interval.md)|  | 

### Return type

[**List[Interval]**](Interval.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Updated interval. |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_interval_type**
> IntervalType set_interval_type(interval_type_set)

Create or update a custom interval type

**Create** (no `id` in the body): send `name` (required) and optional `metadata_schema` / `tags`.

**Update** (with `id`): send the interval type’s `id` and optional `metadata_schema` / `tags` only. Do not send `name` for updates; including `name` returns 400. Renames are not supported.

**Patch (update only)**: `metadata_schema` — if the key is missing, the existing value is kept; if present, it replaces. `tags` — if the key is missing, tags are unchanged; `null` leaves tags unchanged; `[]` clears tags; a non-empty array replaces.

**Built-in types (RUN, BATCH, STATE) cannot be created, set, or deleted.**


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.interval_type import IntervalType
from oden.models.interval_type_set import IntervalTypeSet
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
    api_instance = oden.IntervalsApi(api_client)
    interval_type_set = {"name":"operator id"} # IntervalTypeSet | 

    try:
        # Create or update a custom interval type
        api_response = api_instance.set_interval_type(interval_type_set)
        print("The response of IntervalsApi->set_interval_type:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->set_interval_type: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **interval_type_set** | [**IntervalTypeSet**](IntervalTypeSet.md)|  | 

### Return type

[**IntervalType**](IntervalType.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The interval type after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_interval_type_line_workflows**
> List[IntervalTypeLineWorkflow] set_interval_type_line_workflows(set_interval_type_line_workflows_request)

Set per-line workflows of a custom interval type

Set the workflow of one custom interval type on one or more lines. `interval_type` (id or name) and
`workflows` (at least one `{line, workflow_type}` entry) are required.

`workflow_type` is the desired state on that line:
- `AUTO`: intervals of this type are generated automatically (from a mapped metric; see
  `set_metric_interval_type_mapping`).
- `MANUAL`: intervals are entered by operators.
- `OFF`: the type is disabled on the line but its workflow row is kept.
- `NONE`: remove the workflow from the line entirely.

Idempotent: a line already in the requested state is left untouched. Lines not listed are not changed.
A line may appear only once. If the interval type has never been used on a line's factory, it is
registered on that factory first (that requires the type to already be registered on another factory of
the organization; types that exist only through `set_interval_type` cannot be configured per line yet
and return 400). All changes are applied in one transaction.

Built-in interval types (RUN, BATCH, STATE) are rejected. Requires an organization admin and write
permission on every listed line. Returns one entry per requested line, in request order, with the
resulting workflow (`NONE` for removed).


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.interval_type_line_workflow import IntervalTypeLineWorkflow
from oden.models.set_interval_type_line_workflows_request import SetIntervalTypeLineWorkflowsRequest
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
    api_instance = oden.IntervalsApi(api_client)
    set_interval_type_line_workflows_request = {"interval_type":{"name":"scrap"},"workflows":[{"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},"workflow_type":"AUTO"},{"line":{"name":"Line 2","factory":{"name":"Plant 1"}},"workflow_type":"MANUAL"}]} # SetIntervalTypeLineWorkflowsRequest | 

    try:
        # Set per-line workflows of a custom interval type
        api_response = api_instance.set_interval_type_line_workflows(set_interval_type_line_workflows_request)
        print("The response of IntervalsApi->set_interval_type_line_workflows:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->set_interval_type_line_workflows: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_interval_type_line_workflows_request** | [**SetIntervalTypeLineWorkflowsRequest**](SetIntervalTypeLineWorkflowsRequest.md)|  | 

### Return type

[**List[IntervalTypeLineWorkflow]**](IntervalTypeLineWorkflow.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The resulting workflow on every requested line. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_metric_interval_type_mapping**
> MetricIntervalTypeMapping set_metric_interval_type_mapping(set_metric_interval_type_mapping_request)

Map a metric to a custom interval type

Make a metric feed a custom interval type on the metric's line. `metric_id` and `interval_type`
(id or name) are required. A metric feeds at most one type: mapping it again to a different type
replaces the previous mapping, and mapping it to the type it already feeds changes nothing.

Because a mapping only produces intervals when the type's workflow on the line is `AUTO`, this also sets
that workflow to `AUTO` on the metric's line (creating it, or switching it from `MANUAL`/`OFF`). The
workflow of a previously mapped type is left as it was. If the type has never been used on the line's
factory it is registered there first (same rule as `set_interval_type_line_workflows`). All changes are
applied in one transaction.

Built-in interval types (RUN, BATCH, STATE) are rejected. The metric and the interval type must belong to
the caller's organization. Requires an organization admin and write permission on the metric's line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.metric_interval_type_mapping import MetricIntervalTypeMapping
from oden.models.set_metric_interval_type_mapping_request import SetMetricIntervalTypeMappingRequest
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
    api_instance = oden.IntervalsApi(api_client)
    set_metric_interval_type_mapping_request = {"metric_id":"9a1c7e0e-3f55-4b8e-9d6f-2c4b8f1e7a20","interval_type":{"name":"scrap"}} # SetMetricIntervalTypeMappingRequest | 

    try:
        # Map a metric to a custom interval type
        api_response = api_instance.set_metric_interval_type_mapping(set_metric_interval_type_mapping_request)
        print("The response of IntervalsApi->set_metric_interval_type_mapping:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->set_metric_interval_type_mapping: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_metric_interval_type_mapping_request** | [**SetMetricIntervalTypeMappingRequest**](SetMetricIntervalTypeMappingRequest.md)|  | 

### Return type

[**MetricIntervalTypeMapping**](MetricIntervalTypeMapping.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The mapping after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_interval**
> List[Interval] update_interval(interval)

Update an interval

Update an existing Interval. This endpoint only updates intervals and will not create new ones.

Must include `line`, `type`, and `id`. The `id` must reference an existing interval.

This interval's properties can be modified using the following fields:
- `name`: Update the interval name
- `start_time`: Modify the start time
- `end_time`: Modify the end time
- `metadata`: Update metadata (product, target, category, reason, etc.)

If the interval does not exist, a 404 error will be returned.

**Note:** The `id` must be obtained from either:
- The response when creating an interval via `/v2/interval/set`
- Searching for intervals via `/v2/interval/search`


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.interval import Interval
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
    api_instance = oden.IntervalsApi(api_client)
    interval = {"id":"178b9a1ec20","type":{"name":"RUN"},"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},"metadata":{"product":{"name":"Updated Product"}}} # Interval | 

    try:
        # Update an interval
        api_response = api_instance.update_interval(interval)
        print("The response of IntervalsApi->update_interval:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntervalsApi->update_interval: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **interval** | [**Interval**](Interval.md)|  | 

### Return type

[**List[Interval]**](Interval.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Updated interval. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

