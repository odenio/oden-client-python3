# oden.DashboardsApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**archive_dashboard**](DashboardsApi.md#archive_dashboard) | **POST** /v2/dashboard/archive | Archive a dashboard
[**clone_dashboard**](DashboardsApi.md#clone_dashboard) | **POST** /v2/dashboard/clone | Clone a dashboard into your organization
[**create_dashboard**](DashboardsApi.md#create_dashboard) | **POST** /v2/dashboard/create | Create an empty dashboard
[**create_dashboard_module**](DashboardsApi.md#create_dashboard_module) | **POST** /v2/dashboard_module/create | Add an OQL module to a dashboard
[**delete_dashboard_module**](DashboardsApi.md#delete_dashboard_module) | **POST** /v2/dashboard_module/delete | Delete an OQL dashboard module
[**execute_dashboard**](DashboardsApi.md#execute_dashboard) | **POST** /v2/dashboard/execute | Execute a dashboard
[**get_dashboard**](DashboardsApi.md#get_dashboard) | **POST** /v2/dashboard/get | Get a dashboard and its modules
[**search_dashboards**](DashboardsApi.md#search_dashboards) | **POST** /v2/dashboard/search | List the dashboards you can see
[**update_dashboard**](DashboardsApi.md#update_dashboard) | **POST** /v2/dashboard/update | Update a dashboard&#39;s settings
[**update_dashboard_module**](DashboardsApi.md#update_dashboard_module) | **POST** /v2/dashboard_module/update | Update an OQL dashboard module


# **archive_dashboard**
> Dashboard archive_dashboard(search_unmapped_tags_request_devices_inner)

Archive a dashboard

Archives (deletes) a dashboard by `id` together with all its modules,
and returns the dashboard as it was. Its history is kept. Archiving a
dashboard that is already archived is reported as not found.

Requires an organization admin token. You can only archive a private
dashboard if you created it. A dashboard of another organization is
reported as not found.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.dashboard import Dashboard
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
    api_instance = oden.DashboardsApi(api_client)
    search_unmapped_tags_request_devices_inner = {"id":"0b7c2f5e-3a51-4d0b-9a8e-6d7f1c2b3a4d"} # SearchUnmappedTagsRequestDevicesInner | 

    try:
        # Archive a dashboard
        api_response = api_instance.archive_dashboard(search_unmapped_tags_request_devices_inner)
        print("The response of DashboardsApi->archive_dashboard:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DashboardsApi->archive_dashboard: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_unmapped_tags_request_devices_inner** | [**SearchUnmappedTagsRequestDevicesInner**](SearchUnmappedTagsRequestDevicesInner.md)|  | 

### Return type

[**Dashboard**](Dashboard.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The archived dashboard, without modules. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **clone_dashboard**
> Dashboard clone_dashboard(clone_dashboard_request)

Clone a dashboard into your organization

Creates a new dashboard in your organization that copies every module
(OQL and legacy) of `source_dashboard_id`. The source must be a
dashboard you can read with `get_dashboard`. The copy always belongs to
your organization and you are its creator. Each call creates a new
dashboard; it is not idempotent.

Required: `source_dashboard_id`, `name`. Optional:
- `num_columns` (1-3), `description`, `variables`: copied from the
  source when omitted.
- `private` (default false).
- `usergroup_ids`: teams that can see the copy; each must be a user
  group of your organization.
- `module_name_replacements`: renames copied modules, keyed by the
  exact source module name. Module OQL is copied unchanged.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.clone_dashboard_request import CloneDashboardRequest
from oden.models.dashboard import Dashboard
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
    api_instance = oden.DashboardsApi(api_client)
    clone_dashboard_request = {"source_dashboard_id":"0b7c2f5e-3a51-4d0b-9a8e-6d7f1c2b3a4d","name":"Line 2 overview"} # CloneDashboardRequest | 

    try:
        # Clone a dashboard into your organization
        api_response = api_instance.clone_dashboard(clone_dashboard_request)
        print("The response of DashboardsApi->clone_dashboard:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DashboardsApi->clone_dashboard: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **clone_dashboard_request** | [**CloneDashboardRequest**](CloneDashboardRequest.md)|  | 

### Return type

[**Dashboard**](Dashboard.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The new dashboard. Use &#x60;get_dashboard&#x60; to read its modules. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_dashboard**
> Dashboard create_dashboard(create_dashboard_request)

Create an empty dashboard

Creates a new dashboard with no modules in your organization, with you
as its creator. Add modules with `create_dashboard_module`; to copy an
existing dashboard use `clone_dashboard`. Each call creates a new
dashboard; it is not idempotent.

Required: `name`. Optional: `description`, `private` (default
false), `num_columns` (1-3, default 2), `variables`, and
`usergroup_ids` (teams that can see it; each must be a user group of
your organization).

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.create_dashboard_request import CreateDashboardRequest
from oden.models.dashboard import Dashboard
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
    api_instance = oden.DashboardsApi(api_client)
    create_dashboard_request = {"name":"Line 2 overview"} # CreateDashboardRequest | 

    try:
        # Create an empty dashboard
        api_response = api_instance.create_dashboard(create_dashboard_request)
        print("The response of DashboardsApi->create_dashboard:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DashboardsApi->create_dashboard: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_dashboard_request** | [**CreateDashboardRequest**](CreateDashboardRequest.md)|  | 

### Return type

[**Dashboard**](Dashboard.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The created dashboard. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_dashboard_module**
> DashboardModule create_dashboard_module(create_dashboard_module_request)

Add an OQL module to a dashboard

Adds a new OQL (v2) module to an existing dashboard. Each call creates
a new module; it is not idempotent. Validate the OQL with
`run_oql_query` first.

Required: `dashboard_id`, `name`, `statement`, `visualization`.
Layout: `row` (default 0), `col` (0-based, default 0) and
`num_columns` (default 1) must fit the dashboard's column count:
`col < dashboard.num_columns` and `col + num_columns <=
dashboard.num_columns`. `options` is the visualization's options, as
a JSON object or a JSON-encoded string.

Requires an organization admin token. You can only change a private
dashboard if you created it. `question` and `interpretation` can only
be set by Oden admins.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.create_dashboard_module_request import CreateDashboardModuleRequest
from oden.models.dashboard_module import DashboardModule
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
    api_instance = oden.DashboardsApi(api_client)
    create_dashboard_module_request = {"dashboard_id":"0b7c2f5e-3a51-4d0b-9a8e-6d7f1c2b3a4d","name":"Downtime by reason","statement":"SELECT state_reason, sum(duration) FROM states GROUP BY state_reason","visualization":"table","row":0,"col":0,"num_columns":1} # CreateDashboardModuleRequest | 

    try:
        # Add an OQL module to a dashboard
        api_response = api_instance.create_dashboard_module(create_dashboard_module_request)
        print("The response of DashboardsApi->create_dashboard_module:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DashboardsApi->create_dashboard_module: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_dashboard_module_request** | [**CreateDashboardModuleRequest**](CreateDashboardModuleRequest.md)|  | 

### Return type

[**DashboardModule**](DashboardModule.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The created module. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_dashboard_module**
> DashboardModule delete_dashboard_module(search_unmapped_tags_request_devices_inner)

Delete an OQL dashboard module

Removes an OQL (v2) module from its dashboard by `id` and returns the
module as it was. The module's history is kept. Deleting a module that
is already deleted, or a legacy (v1) module, is reported as not found.

Requires an organization admin token. You can only change a private
dashboard if you created it.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.dashboard_module import DashboardModule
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
    api_instance = oden.DashboardsApi(api_client)
    search_unmapped_tags_request_devices_inner = {"id":"7d1e2c3b-4a59-4f6e-8d7c-1b2a3c4d5e6f"} # SearchUnmappedTagsRequestDevicesInner | 

    try:
        # Delete an OQL dashboard module
        api_response = api_instance.delete_dashboard_module(search_unmapped_tags_request_devices_inner)
        print("The response of DashboardsApi->delete_dashboard_module:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DashboardsApi->delete_dashboard_module: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_unmapped_tags_request_devices_inner** | [**SearchUnmappedTagsRequestDevicesInner**](SearchUnmappedTagsRequestDevicesInner.md)|  | 

### Return type

[**DashboardModule**](DashboardModule.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The deleted module. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **execute_dashboard**
> List[DashboardExecuteResult] execute_dashboard(dashboard_execute_request)

Execute a dashboard

Execute every module in a dashboard with shared time-range and filter
overrides, returning the columns and rows produced by each module.

Modules execute in parallel and are reported in the dashboard's stored
module order. Per-module failures (parse, dispatch) land in the
`error` field of that module's result; siblings continue to run.

Known v1 limitations:
- Template variables (`{var_name}` in stored OQL) are not substituted
  server-side. Modules containing unsubstituted placeholders will
  fail at parse time.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.dashboard_execute_request import DashboardExecuteRequest
from oden.models.dashboard_execute_result import DashboardExecuteResult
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
    api_instance = oden.DashboardsApi(api_client)
    dashboard_execute_request = oden.DashboardExecuteRequest() # DashboardExecuteRequest | 

    try:
        # Execute a dashboard
        api_response = api_instance.execute_dashboard(dashboard_execute_request)
        print("The response of DashboardsApi->execute_dashboard:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DashboardsApi->execute_dashboard: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **dashboard_execute_request** | [**DashboardExecuteRequest**](DashboardExecuteRequest.md)|  | 

### Return type

[**List[DashboardExecuteResult]**](DashboardExecuteResult.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Dashboard loaded and each module executed. Individual modules may still report &#x60;error&#x60; in their result; this is not a 200/non-200 distinction.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**429** | Too many requests |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_dashboard**
> Dashboard get_dashboard(get_dashboard_request)

Get a dashboard and its modules

Returns one dashboard's metadata (name, description, column count,
privacy, variables, creator) and its OQL (v2) modules with their full
statement, visualization, options and grid layout. Modules are ordered
top-to-bottom, left-to-right. Legacy (v1, non-OQL) modules are not
included.

`dashboard.id` is required. Find it with `search_dashboards`, or in
the dashboard's URL in the Oden app.

Requires an organization admin token. A dashboard of another
organization is reported as not found. `question` and `interpretation`
on modules are only returned to Oden admins.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.dashboard import Dashboard
from oden.models.get_dashboard_request import GetDashboardRequest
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
    api_instance = oden.DashboardsApi(api_client)
    get_dashboard_request = {"dashboard":{"id":"0b7c2f5e-3a51-4d0b-9a8e-6d7f1c2b3a4d"}} # GetDashboardRequest | 

    try:
        # Get a dashboard and its modules
        api_response = api_instance.get_dashboard(get_dashboard_request)
        print("The response of DashboardsApi->get_dashboard:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DashboardsApi->get_dashboard: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **get_dashboard_request** | [**GetDashboardRequest**](GetDashboardRequest.md)|  | 

### Return type

[**Dashboard**](Dashboard.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The dashboard with its modules. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_dashboards**
> List[Dashboard] search_dashboards(search_dashboards_request)

List the dashboards you can see

Lists the active dashboards of your organization that you can see,
without their modules (use `get_dashboard` for those). Filter with
`name_contains` (case-insensitive); omit it to list all. Results are
ordered by creation time.

Visibility follows the Oden app's dashboard list:
- Private dashboards are only listed for their creator.
- Organization admins and Oden admins see every other dashboard.
- Other users see a non-private dashboard only when it has no teams
  (`usergroups`) or they belong to one of its teams.

Any user of the organization can search; reading a dashboard's
modules with `get_dashboard` still requires an organization admin.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.dashboard import Dashboard
from oden.models.search_dashboards_request import SearchDashboardsRequest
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
    api_instance = oden.DashboardsApi(api_client)
    search_dashboards_request = {} # SearchDashboardsRequest | 

    try:
        # List the dashboards you can see
        api_response = api_instance.search_dashboards(search_dashboards_request)
        print("The response of DashboardsApi->search_dashboards:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DashboardsApi->search_dashboards: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_dashboards_request** | [**SearchDashboardsRequest**](SearchDashboardsRequest.md)|  | 

### Return type

[**List[Dashboard]**](Dashboard.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching dashboards, without modules. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_dashboard**
> Dashboard update_dashboard(update_dashboard_request)

Update a dashboard's settings

Updates a dashboard's `name`, `description`, `private`, `num_columns`,
`variables` and teams (`usergroup_ids`) by `id`. Fields you omit keep
their current value; `description: ""` clears the description,
`usergroup_ids: []` detaches every team. Modules are not changed; use
the `*_dashboard_module` endpoints for those.

`num_columns` (1-3) cannot be smaller than the columns the
dashboard's modules already use (400). `usergroup_ids` must be user
groups of the dashboard's organization.

Requires an organization admin token. You can only change a private
dashboard if you created it. A dashboard of another organization is
reported as not found.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.dashboard import Dashboard
from oden.models.update_dashboard_request import UpdateDashboardRequest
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
    api_instance = oden.DashboardsApi(api_client)
    update_dashboard_request = {"id":"0b7c2f5e-3a51-4d0b-9a8e-6d7f1c2b3a4d","name":"Line 2 overview"} # UpdateDashboardRequest | 

    try:
        # Update a dashboard's settings
        api_response = api_instance.update_dashboard(update_dashboard_request)
        print("The response of DashboardsApi->update_dashboard:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DashboardsApi->update_dashboard: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_dashboard_request** | [**UpdateDashboardRequest**](UpdateDashboardRequest.md)|  | 

### Return type

[**Dashboard**](Dashboard.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The dashboard after the update, without modules. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_dashboard_module**
> DashboardModule update_dashboard_module(update_dashboard_module_request)

Update an OQL dashboard module

Updates an OQL (v2) module by `id`. Fields you omit keep their current
value; send `description: ""` to clear the description. Legacy (v1)
modules cannot be updated here and are reported as not found.

The resulting `col` / `num_columns` must fit the dashboard's column
count (see `create_dashboard_module`).

Requires an organization admin token. You can only change a private
dashboard if you created it. `question` and `interpretation` can only
be set by Oden admins.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.dashboard_module import DashboardModule
from oden.models.update_dashboard_module_request import UpdateDashboardModuleRequest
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
    api_instance = oden.DashboardsApi(api_client)
    update_dashboard_module_request = {"id":"7d1e2c3b-4a59-4f6e-8d7c-1b2a3c4d5e6f","statement":"SELECT state_reason, count() FROM states GROUP BY state_reason"} # UpdateDashboardModuleRequest | 

    try:
        # Update an OQL dashboard module
        api_response = api_instance.update_dashboard_module(update_dashboard_module_request)
        print("The response of DashboardsApi->update_dashboard_module:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DashboardsApi->update_dashboard_module: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_dashboard_module_request** | [**UpdateDashboardModuleRequest**](UpdateDashboardModuleRequest.md)|  | 

### Return type

[**DashboardModule**](DashboardModule.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The module after the update. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

