# oden.StatesApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_state_category**](StatesApi.md#delete_state_category) | **POST** /v2/state_category/delete | Delete a state category
[**delete_state_reasons**](StatesApi.md#delete_state_reasons) | **POST** /v2/state_reason/delete | Remove a state reason from one or more lines
[**search_state_categories**](StatesApi.md#search_state_categories) | **POST** /v2/state_category/search | Search state categories
[**search_state_reasons**](StatesApi.md#search_state_reasons) | **POST** /v2/state_reason/search | Search state reasons on one or more lines
[**set_state_category**](StatesApi.md#set_state_category) | **POST** /v2/state_category/set | Create or update a state category
[**set_state_reasons**](StatesApi.md#set_state_reasons) | **POST** /v2/state_reason/set | Create a state reason on one or more lines
[**update_state_reasons**](StatesApi.md#update_state_reasons) | **POST** /v2/state_reason/update | Rename, activate or deactivate a state reason on one or more lines


# **delete_state_category**
> StateCategoryDetail delete_state_category(state_category)

Delete a state category

Permanently deletes one of your organization's own state categories,
named by `id` or by `name`. Oden's built-in categories cannot be deleted
(400), and a category of another organization is reported as not found.

Only a category that nothing refers to can be deleted. A category that
has ever had state reasons (including ones since removed with
`delete_state_reasons`), labeled states, or state duration thresholds is
kept, and the call returns 409; deactivate it instead with
`set_state_category` and `active: false`, which hides it from operators
without losing history. Reasons are never deleted as a side effect.

Deleting is not repeatable: once the category is gone, a second call
returns 404. Returns the deleted category.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.state_category import StateCategory
from oden.models.state_category_detail import StateCategoryDetail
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
    api_instance = oden.StatesApi(api_client)
    state_category = {"id":42} # StateCategory | 

    try:
        # Delete a state category
        api_response = api_instance.delete_state_category(state_category)
        print("The response of StatesApi->delete_state_category:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatesApi->delete_state_category: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **state_category** | [**StateCategory**](StateCategory.md)|  | 

### Return type

[**StateCategoryDetail**](StateCategoryDetail.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The deleted state category. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_state_reasons**
> List[StateReasonDetail] delete_state_reasons(delete_state_reasons_request)

Remove a state reason from one or more lines

Removes the reason `name` under `category` from every line in `lines`.
States already labeled with it keep their label; the reason is just no
longer defined on the line. To hide a reason while keeping it, use
`update_state_reasons` with `active: false` instead.

Lines that do not have the reason are skipped, so calling this again
is a no-op. Returns the reasons that were removed, in request order
(empty when there was nothing to remove).

`category` may be given by `id` or `name`, and may be one of Oden's
built-in categories; only reasons on your own lines are removed.

Requires an organization admin token and write access to every line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.delete_state_reasons_request import DeleteStateReasonsRequest
from oden.models.state_reason_detail import StateReasonDetail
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
    api_instance = oden.StatesApi(api_client)
    delete_state_reasons_request = {"lines":[{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},{"id":"5f1e9c0a-2b7d-4c3e-9a1f-7d2b8e4c6a10"}],"category":{"name":"Unplanned Downtime"},"name":"U108: Equipment - Work Order"} # DeleteStateReasonsRequest | 

    try:
        # Remove a state reason from one or more lines
        api_response = api_instance.delete_state_reasons(delete_state_reasons_request)
        print("The response of StatesApi->delete_state_reasons:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatesApi->delete_state_reasons: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_state_reasons_request** | [**DeleteStateReasonsRequest**](DeleteStateReasonsRequest.md)|  | 

### Return type

[**List[StateReasonDetail]**](StateReasonDetail.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The state reasons that were removed. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_state_categories**
> List[StateCategoryDetail] search_state_categories(state_category_search)

Search state categories

Returns the state categories available to your organization, including
Oden's built-in ones. Filter by `id` or `name`; omit both to list all.
Built-in categories have no `organization` and cannot be modified.

`type` summarises how the platform treats time in the category:
- `uptime`: producing good product
- `scrapping`: running but not producing good product
- `planned_downtime`, `unplanned_downtime`: not running


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.state_category_detail import StateCategoryDetail
from oden.models.state_category_search import StateCategorySearch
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
    api_instance = oden.StatesApi(api_client)
    state_category_search = {} # StateCategorySearch | 

    try:
        # Search state categories
        api_response = api_instance.search_state_categories(state_category_search)
        print("The response of StatesApi->search_state_categories:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatesApi->search_state_categories: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **state_category_search** | [**StateCategorySearch**](StateCategorySearch.md)|  | 

### Return type

[**List[StateCategoryDetail]**](StateCategoryDetail.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching state categories. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_state_reasons**
> List[StateReasonDetail] search_state_reasons(state_reason_search)

Search state reasons on one or more lines

Returns the state reasons defined on every line in `lines` (required; each
by `id`, or by `name` plus `factory`), optionally restricted to one
`category` (by `id` or `name`). Each result names its line, so one request
can audit a whole fleet. Inactive reasons are included, with
`active: false`.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.state_reason_detail import StateReasonDetail
from oden.models.state_reason_search import StateReasonSearch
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
    api_instance = oden.StatesApi(api_client)
    state_reason_search = {"lines":[{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"}]} # StateReasonSearch | 

    try:
        # Search state reasons on one or more lines
        api_response = api_instance.search_state_reasons(state_reason_search)
        print("The response of StatesApi->search_state_reasons:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatesApi->search_state_reasons: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **state_reason_search** | [**StateReasonSearch**](StateReasonSearch.md)|  | 

### Return type

[**List[StateReasonDetail]**](StateReasonDetail.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching state reasons. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_state_category**
> StateCategoryDetail set_state_category(state_category_set)

Create or update a state category

**Create** (no `id`): `name` and `type` are required. If a category with
that `name` already exists for your organization and has the same `type`,
it is returned unchanged; a different `type` is a 409.

**Update** (with `id`): fields you omit keep their current value. Built-in
categories (no organization) cannot be updated.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.state_category_detail import StateCategoryDetail
from oden.models.state_category_set import StateCategorySet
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
    api_instance = oden.StatesApi(api_client)
    state_category_set = {"name":"Unplanned Downtime","type":"unplanned_downtime"} # StateCategorySet | 

    try:
        # Create or update a state category
        api_response = api_instance.set_state_category(state_category_set)
        print("The response of StatesApi->set_state_category:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatesApi->set_state_category: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **state_category_set** | [**StateCategorySet**](StateCategorySet.md)|  | 

### Return type

[**StateCategoryDetail**](StateCategoryDetail.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The state category after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_state_reasons**
> List[StateReasonDetail] set_state_reasons(state_reason_set)

Create a state reason on one or more lines

Ensures the reason `name` exists under `category` on every line in
`lines`. Lines that already have it are returned as they are; the rest
are created in one transaction. The response has one entry per line, in
request order, so calling this again is a no-op.

`category` may be given by `id` or `name` and must be one of your
organization's own categories; Oden's built-in categories are read-only.
`active` defaults to true and also re-activates an existing inactive
reason (or deactivates with `false`).

Requires an organization admin token and write access to every line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.state_reason_detail import StateReasonDetail
from oden.models.state_reason_set import StateReasonSet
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
    api_instance = oden.StatesApi(api_client)
    state_reason_set = {"lines":[{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},{"id":"5f1e9c0a-2b7d-4c3e-9a1f-7d2b8e4c6a10"}],"category":{"name":"Unplanned Downtime"},"name":"U108: Equipment - Work Order"} # StateReasonSet | 

    try:
        # Create a state reason on one or more lines
        api_response = api_instance.set_state_reasons(state_reason_set)
        print("The response of StatesApi->set_state_reasons:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatesApi->set_state_reasons: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **state_reason_set** | [**StateReasonSet**](StateReasonSet.md)|  | 

### Return type

[**List[StateReasonDetail]**](StateReasonDetail.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The state reason on each requested line. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_state_reasons**
> List[StateReasonDetail] update_state_reasons(update_state_reasons_request)

Rename, activate or deactivate a state reason on one or more lines

Changes the existing reason `name` under `category` on every line in
`lines`: `new_name` renames it, and `active` activates (`true`) or
deactivates (`false`) it. Give at least one of the two; fields you omit
keep each line's current value. Deactivated reasons stay on the line and
in history but are no longer offered to operators.

Every line must already have the reason (create it with
`set_state_reasons`); a line without it is a 404 and nothing is
changed. A line that already has a reason called `new_name` under the
category, besides the one being renamed, is a 409.

Calling this again is a no-op: a line whose reason already carries
`new_name` (and no longer `name`) counts as renamed, and lines already
in the requested state are returned unchanged. The response has one
entry per line, in request order. Lines are updated one at a time, so if
the call fails part way, call it again to finish.

`category` may be given by `id` or `name`, and may be one of Oden's
built-in categories; only reasons on your own lines are changed.

Requires an organization admin token and write access to every line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.state_reason_detail import StateReasonDetail
from oden.models.update_state_reasons_request import UpdateStateReasonsRequest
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
    api_instance = oden.StatesApi(api_client)
    update_state_reasons_request = {"lines":[{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},{"id":"5f1e9c0a-2b7d-4c3e-9a1f-7d2b8e4c6a10"}],"category":{"name":"Unplanned Downtime"},"name":"U108: Equipment - Work Order","active":false} # UpdateStateReasonsRequest | 

    try:
        # Rename, activate or deactivate a state reason on one or more lines
        api_response = api_instance.update_state_reasons(update_state_reasons_request)
        print("The response of StatesApi->update_state_reasons:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatesApi->update_state_reasons: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_state_reasons_request** | [**UpdateStateReasonsRequest**](UpdateStateReasonsRequest.md)|  | 

### Return type

[**List[StateReasonDetail]**](StateReasonDetail.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The state reason on each requested line after the update. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

