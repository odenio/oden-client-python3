# oden.MetricGroupsApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_metric_group**](MetricGroupsApi.md#delete_metric_group) | **POST** /v2/metric_group/delete | Delete a metric group
[**delete_metric_group_mappings**](MetricGroupsApi.md#delete_metric_group_mappings) | **POST** /v2/metric_group_mappings/delete | Unmap metrics from metric groups
[**search_metric_groups**](MetricGroupsApi.md#search_metric_groups) | **POST** /v2/metric_group/search | Search metric groups
[**set_metric_group**](MetricGroupsApi.md#set_metric_group) | **POST** /v2/metric_group/set | Create or update a metric group
[**set_metric_group_labels**](MetricGroupsApi.md#set_metric_group_labels) | **POST** /v2/metric_group_labels/set | Replace a metric group&#39;s labels
[**set_metric_group_mappings**](MetricGroupsApi.md#set_metric_group_mappings) | **POST** /v2/metric_group_mappings/set | Map metrics into metric groups


# **delete_metric_group**
> MetricGroup delete_metric_group(delete_metric_group_request)

Delete a metric group

Deletes one of your organization's metric groups, identified by `id` or
by `name`. Deleting also removes every metric's mapping into the group,
the group's labels, and the targets defined on it. History is kept, but
there is no undelete endpoint.

Returns the group as it was before deletion. A group that does not
exist (or was already deleted) is a 404.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.delete_metric_group_request import DeleteMetricGroupRequest
from oden.models.metric_group import MetricGroup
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
    api_instance = oden.MetricGroupsApi(api_client)
    delete_metric_group_request = {"metric_group":{"id":"6f3b3a52-1d4e-4c1a-9a35-2c8f0b7d9e11"}} # DeleteMetricGroupRequest | 

    try:
        # Delete a metric group
        api_response = api_instance.delete_metric_group(delete_metric_group_request)
        print("The response of MetricGroupsApi->delete_metric_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MetricGroupsApi->delete_metric_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_metric_group_request** | [**DeleteMetricGroupRequest**](DeleteMetricGroupRequest.md)|  | 

### Return type

[**MetricGroup**](MetricGroup.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The deleted metric group. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_metric_group_mappings**
> List[MetricGroupMapping] delete_metric_group_mappings(set_metric_group_mappings_request)

Unmap metrics from metric groups

Removes each `metric_id` from its `metric_group` (by `id` or `name`).
The metric and the group themselves are not deleted. A metric that is
not in the group is reported with `changed: false`, so calling this
again is a no-op.

The same checks as `set_metric_group_mappings` apply (metric on a
writable line of the group's organization), and the request is applied
in one transaction. At most 500 mappings per request.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.metric_group_mapping import MetricGroupMapping
from oden.models.set_metric_group_mappings_request import SetMetricGroupMappingsRequest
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
    api_instance = oden.MetricGroupsApi(api_client)
    set_metric_group_mappings_request = {"mappings":[{"metric_id":"0b7a6c1e-4f2d-4e8b-9c3a-5d1e2f3a4b5c","metric_group":{"id":"6f3b3a52-1d4e-4c1a-9a35-2c8f0b7d9e11"}}]} # SetMetricGroupMappingsRequest | 

    try:
        # Unmap metrics from metric groups
        api_response = api_instance.delete_metric_group_mappings(set_metric_group_mappings_request)
        print("The response of MetricGroupsApi->delete_metric_group_mappings:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MetricGroupsApi->delete_metric_group_mappings: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_metric_group_mappings_request** | [**SetMetricGroupMappingsRequest**](SetMetricGroupMappingsRequest.md)|  | 

### Return type

[**List[MetricGroupMapping]**](MetricGroupMapping.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One result per requested mapping, in request order. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_metric_groups**
> List[MetricGroup] search_metric_groups(metric_group)

Search metric groups

Search for a specific Metric Group:

- `name`
- `match: unique` or omit

OR

- `id`
- `match: unique` or omit

Search for all Metric Groups:
- `match: all`

Each result includes the group's current `labels`.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.metric_group import MetricGroup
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
    api_instance = oden.MetricGroupsApi(api_client)
    metric_group = {"match":"all"} # MetricGroup | 

    try:
        # Search metric groups
        api_response = api_instance.search_metric_groups(metric_group)
        print("The response of MetricGroupsApi->search_metric_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MetricGroupsApi->search_metric_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **metric_group** | [**MetricGroup**](MetricGroup.md)|  | 

### Return type

[**List[MetricGroup]**](MetricGroup.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of metric groups. |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**404** | Entity not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_metric_group**
> MetricGroup set_metric_group(set_metric_group_request)

Create or update a metric group

A metric group is your organization's name for one kind of measurement
(for example "Line Speed" or "Melt Temperature") that metrics on many
lines are mapped into. Its `unit_kind_of_quantity` says what the
measurement is (`VELOCITY`, `TEMPERATURE`, ...); a metric can only be
mapped into a group whose kind matches the metric's unit.

**Create** (no `id`): `name` and `unit_kind_of_quantity` are required.
The group is created in your organization. If your organization
already has a group with exactly this `name`, it is not duplicated:
with the same `unit_kind_of_quantity` it is returned (with
`description` applied when you sent one), and with a different
`unit_kind_of_quantity` the request is a 409. Calling create again is
therefore safe.

**Update** (with `id`): fields you omit keep their current value. A
group cannot be moved to another organization. Renaming onto the name
of another of the organization's groups is a 409. Changing
`unit_kind_of_quantity` clears the unit of every metric mapped into
the group, because those units no longer match.

Labels are not changed here; use `set_metric_group_labels`. The
response includes the group's current labels.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.metric_group import MetricGroup
from oden.models.set_metric_group_request import SetMetricGroupRequest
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
    api_instance = oden.MetricGroupsApi(api_client)
    set_metric_group_request = {"name":"Line Speed","description":"Speed of the line at the haul-off","unit_kind_of_quantity":"VELOCITY"} # SetMetricGroupRequest | 

    try:
        # Create or update a metric group
        api_response = api_instance.set_metric_group(set_metric_group_request)
        print("The response of MetricGroupsApi->set_metric_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MetricGroupsApi->set_metric_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_metric_group_request** | [**SetMetricGroupRequest**](SetMetricGroupRequest.md)|  | 

### Return type

[**MetricGroup**](MetricGroup.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The metric group after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_metric_group_labels**
> MetricGroup set_metric_group_labels(set_metric_group_labels_request)

Replace a metric group's labels

Labels tell the platform what a metric group means for a line, for
example which group is a line's `PERFORMANCE` (speed), `PRODUCTION`
(output count) or `QUALITY` measure.

**This replaces the group's whole label set.** Labels you leave out are
removed, and `labels: []` clears them all. To add one label, read the
current labels with `search_metric_groups` and send them back together
with the new one.

`priority` is required (an integer of 1 or more) for `COST`,
`COST_TARGET`, `CYCLE_TIME`, `MATERIAL`, `PERFORMANCE`, `PRODUCTION` and
`QUALITY`, and optional for the others. When a line has metrics in
several groups with the same label, the group with the lowest priority
number wins. Within an organization each (label, priority) pair can be
held by only one group; taking a pair another group holds is a 409 that
names that group.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.metric_group import MetricGroup
from oden.models.set_metric_group_labels_request import SetMetricGroupLabelsRequest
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
    api_instance = oden.MetricGroupsApi(api_client)
    set_metric_group_labels_request = {"metric_group":{"name":"Line Speed"},"labels":[{"name":"PERFORMANCE","priority":1},{"name":"PROCESS"}]} # SetMetricGroupLabelsRequest | 

    try:
        # Replace a metric group's labels
        api_response = api_instance.set_metric_group_labels(set_metric_group_labels_request)
        print("The response of MetricGroupsApi->set_metric_group_labels:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MetricGroupsApi->set_metric_group_labels: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_metric_group_labels_request** | [**SetMetricGroupLabelsRequest**](SetMetricGroupLabelsRequest.md)|  | 

### Return type

[**MetricGroup**](MetricGroup.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The metric group with its new labels. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_metric_group_mappings**
> List[MetricGroupMapping] set_metric_group_mappings(set_metric_group_mappings_request)

Map metrics into metric groups

Maps each `metric_id` into its `metric_group` (by `id` or `name`). A
metric may belong to several groups; existing mappings are kept and
reported with `changed: false`, so calling this again is a no-op.

Every metric must be an active metric on a line of the group's
organization that you can write to, and a metric that has a unit must
have one whose kind matches the group's `unit_kind_of_quantity`. The
whole request is checked before anything is written, then applied in
one transaction: either every mapping is made or none is. At most 500
mappings per request.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.metric_group_mapping import MetricGroupMapping
from oden.models.set_metric_group_mappings_request import SetMetricGroupMappingsRequest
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
    api_instance = oden.MetricGroupsApi(api_client)
    set_metric_group_mappings_request = {"mappings":[{"metric_id":"0b7a6c1e-4f2d-4e8b-9c3a-5d1e2f3a4b5c","metric_group":{"name":"Line Speed"}},{"metric_id":"9e8d7c6b-5a4f-4e3d-8c2b-1a0f9e8d7c6b","metric_group":{"name":"Line Speed"}}]} # SetMetricGroupMappingsRequest | 

    try:
        # Map metrics into metric groups
        api_response = api_instance.set_metric_group_mappings(set_metric_group_mappings_request)
        print("The response of MetricGroupsApi->set_metric_group_mappings:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MetricGroupsApi->set_metric_group_mappings: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_metric_group_mappings_request** | [**SetMetricGroupMappingsRequest**](SetMetricGroupMappingsRequest.md)|  | 

### Return type

[**List[MetricGroupMapping]**](MetricGroupMapping.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One result per requested mapping, in request order. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

