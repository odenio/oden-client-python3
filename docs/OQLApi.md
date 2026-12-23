# oden.OQLApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_oql_macro**](OQLApi.md#delete_oql_macro) | **POST** /v2/oql_macro/delete | Delete an OQL macro
[**restore_oql_macro_revision**](OQLApi.md#restore_oql_macro_revision) | **POST** /v2/oql_macro_revision/restore | Restore an OQL macro to an earlier revision
[**run_oql_query**](OQLApi.md#run_oql_query) | **POST** /v2/oql/query | Run an OQL query
[**search_oql_macro_revisions**](OQLApi.md#search_oql_macro_revisions) | **POST** /v2/oql_macro_revision/search | List an OQL macro&#39;s revisions
[**search_oql_macros**](OQLApi.md#search_oql_macros) | **POST** /v2/oql_macro/search | Search OQL macros
[**set_oql_macro**](OQLApi.md#set_oql_macro) | **POST** /v2/oql_macro/set | Create or update an OQL macro


# **delete_oql_macro**
> OQLMacro delete_oql_macro(search_unmapped_tags_request_devices_inner)

Delete an OQL macro

Deletes a macro by `id` (required) and returns it as it was before deletion.
A macro that is still in use, for example by a page, an app, a scheduled query
or an OQL-generated metric, is not deleted: the call returns a 412 that says
what uses it. Remove those uses first. The revision history is kept, and
`search_oql_macro_revisions` still lists it. Deleting an already deleted
macro, or another organization's macro, is a 404.

Requires an organization admin token; global macros can be deleted only by
Oden admins.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.oql_macro import OQLMacro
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
    api_instance = oden.OQLApi(api_client)
    search_unmapped_tags_request_devices_inner = {"id":"6a1f3c1e-5b8e-4f43-9a77-1f2f4c9b0c11"} # SearchUnmappedTagsRequestDevicesInner | 

    try:
        # Delete an OQL macro
        api_response = api_instance.delete_oql_macro(search_unmapped_tags_request_devices_inner)
        print("The response of OQLApi->delete_oql_macro:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OQLApi->delete_oql_macro: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_unmapped_tags_request_devices_inner** | [**SearchUnmappedTagsRequestDevicesInner**](SearchUnmappedTagsRequestDevicesInner.md)|  | 

### Return type

[**OQLMacro**](OQLMacro.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The macro as it was before deletion. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**412** | The request is valid, but cannot be carried out in the current state: the data it needs is not available yet, or the entity is still in use.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **restore_oql_macro_revision**
> OQLMacro restore_oql_macro_revision(restore_oql_macro_revision_request)

Restore an OQL macro to an earlier revision

Writes the `name`, `expansion`, `description`, `variables`, `returns` and
`update_frequency` of revision `revision` of macro `id` as a new revision,
and returns the macro after the restore. Earlier revisions are untouched,
so a restore can itself be undone. `forge_enabled` keeps its current value.
Both `id` and `revision` are required.

A deleted macro cannot be restored (400); create a new one with
`set_oql_macro` from the revision's content instead. If the restored
`name` is now used by another macro of your organization, the restore is a
409.

Requires an organization admin token; global macros can be restored only by
Oden admins. Another organization's macro, or a revision that does not
exist, is a 404.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.oql_macro import OQLMacro
from oden.models.restore_oql_macro_revision_request import RestoreOqlMacroRevisionRequest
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
    api_instance = oden.OQLApi(api_client)
    restore_oql_macro_revision_request = {"id":"6a1f3c1e-5b8e-4f43-9a77-1f2f4c9b0c11","revision":3} # RestoreOqlMacroRevisionRequest | 

    try:
        # Restore an OQL macro to an earlier revision
        api_response = api_instance.restore_oql_macro_revision(restore_oql_macro_revision_request)
        print("The response of OQLApi->restore_oql_macro_revision:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OQLApi->restore_oql_macro_revision: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **restore_oql_macro_revision_request** | [**RestoreOqlMacroRevisionRequest**](RestoreOqlMacroRevisionRequest.md)|  | 

### Return type

[**OQLMacro**](OQLMacro.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The macro after the restore. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **run_oql_query**
> run_oql_query(oql_query, format=format)

Run an OQL query

Run an OQL (Oden Query Language) query.

For reference on writing OQL queries, see:

[https://platform.oden.app/knowledge/how-do-i-write-queries-in-oden-query-language-oql](https://platform.oden.app/knowledge/how-do-i-write-queries-in-oden-query-language-oql)


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.oql_query import OQLQuery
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
    api_instance = oden.OQLApi(api_client)
    oql_query = oden.OQLQuery() # OQLQuery | 
    format = json # str | Format of the response. Can be `json`, `jsonextended` or `csv`. If unspecified, defaults to `jsonextended`.  (optional) (default to json)

    try:
        # Run an OQL query
        api_instance.run_oql_query(oql_query, format=format)
    except Exception as e:
        print("Exception when calling OQLApi->run_oql_query: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **oql_query** | [**OQLQuery**](OQLQuery.md)|  | 
 **format** | **str**| Format of the response. Can be &#x60;json&#x60;, &#x60;jsonextended&#x60; or &#x60;csv&#x60;. If unspecified, defaults to &#x60;jsonextended&#x60;.  | [optional] [default to json]

### Return type

void (empty response body)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful response |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**412** | The request is valid, but cannot be carried out in the current state: the data it needs is not available yet, or the entity is still in use.  |  -  |
**429** | Too many requests |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_oql_macro_revisions**
> List[OQLMacroRevision] search_oql_macro_revisions(search_oql_macro_revisions_request)

List an OQL macro's revisions

Returns the revision history of one macro (`id` required), newest first,
including deleted macros. Each revision carries the full macro content at
that point, when it was in effect (`valid_from`/`valid_to`; `valid_to` is
absent on the current revision) and who wrote it. The final revision of a
deleted macro has `deleted: true`. `limit` caps how many are returned
(default 20, maximum 200).

Use a `revision` number with `restore_oql_macro_revision` to roll back.

Any user of the organization may list revisions of its own and global
macros; another organization's macro is a 404.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.oql_macro_revision import OQLMacroRevision
from oden.models.search_oql_macro_revisions_request import SearchOqlMacroRevisionsRequest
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
    api_instance = oden.OQLApi(api_client)
    search_oql_macro_revisions_request = {"id":"6a1f3c1e-5b8e-4f43-9a77-1f2f4c9b0c11","limit":10} # SearchOqlMacroRevisionsRequest | 

    try:
        # List an OQL macro's revisions
        api_response = api_instance.search_oql_macro_revisions(search_oql_macro_revisions_request)
        print("The response of OQLApi->search_oql_macro_revisions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OQLApi->search_oql_macro_revisions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_oql_macro_revisions_request** | [**SearchOqlMacroRevisionsRequest**](SearchOqlMacroRevisionsRequest.md)|  | 

### Return type

[**List[OQLMacroRevision]**](OQLMacroRevision.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The macro&#39;s revisions, newest first. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_oql_macros**
> List[OQLMacro] search_oql_macros(search_oql_macros_request)

Search OQL macros

Lists the OQL macros your organization can use: its own macros plus Oden's
global macros (`global: true`). Filter by exact `id`, exact `name`, or a
case-insensitive `name_contains` substring; omit all filters to list every
macro. Filters combine with AND. No match returns an empty list.

A macro's `id` is the `datasetId` Page Builder components reference, and the
`macro_id` of turbine scheduled queries. Macros with a `returns` schema
(`is_dataset: true`) are usable as Page Builder datasets.

Any user of the organization may search.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.oql_macro import OQLMacro
from oden.models.search_oql_macros_request import SearchOqlMacrosRequest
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
    api_instance = oden.OQLApi(api_client)
    search_oql_macros_request = {} # SearchOqlMacrosRequest | 

    try:
        # Search OQL macros
        api_response = api_instance.search_oql_macros(search_oql_macros_request)
        print("The response of OQLApi->search_oql_macros:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OQLApi->search_oql_macros: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_oql_macros_request** | [**SearchOqlMacrosRequest**](SearchOqlMacrosRequest.md)|  | 

### Return type

[**List[OQLMacro]**](OQLMacro.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching macros. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_oql_macro**
> OQLMacro set_oql_macro(set_oql_macro_request)

Create or update an OQL macro

**Create** (no `id`): `name` and `expansion` are required. The macro is
created in your organization. A name already used by another active macro
of your organization is a 409; update that macro by `id` instead. Create is
not idempotent: repeating it after a success returns 409.

**Update** (with `id`): fields you omit keep their current value; send
`description: ""` to clear the description, and `null` for `variables`,
`returns` or `update_frequency` to clear them. Every update writes a new
revision (see `search_oql_macro_revisions`). Another organization's macro
is reported as not found. Updating a deleted macro is a 404.

`name` is the macro's call signature, e.g. `line_oee($line_id, $start, $end)`,
and `expansion` is the OQL body, with `$variable` placeholders for the
parameters. The body is not executed or validated here; run it with
`run_oql_query` first. When a dashboard, page or scheduled query uses the
macro, it runs with the permissions of the user viewing or running it.

Requires an organization admin token. Global macros (`global: true`) can be
created, updated or deleted only by Oden admins, and only Oden admins can
set `forge_enabled`.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.oql_macro import OQLMacro
from oden.models.set_oql_macro_request import SetOqlMacroRequest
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
    api_instance = oden.OQLApi(api_client)
    set_oql_macro_request = {"name":"line_throughput($line_id, $start, $end)","expansion":"metric(line: $line_id, group: \"Throughput\") | range($start, $end) | avg()","description":"Average throughput for one line","returns":[{"name":"value","type":"number","index":0}]} # SetOqlMacroRequest | 

    try:
        # Create or update an OQL macro
        api_response = api_instance.set_oql_macro(set_oql_macro_request)
        print("The response of OQLApi->set_oql_macro:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OQLApi->set_oql_macro: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_oql_macro_request** | [**SetOqlMacroRequest**](SetOqlMacroRequest.md)|  | 

### Return type

[**OQLMacro**](OQLMacro.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The macro after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

