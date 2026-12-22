# oden.ShiftsApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_shift_group**](ShiftsApi.md#delete_shift_group) | **POST** /v2/shift_group/delete | Delete a shift group and its shifts
[**search_shift_groups**](ShiftsApi.md#search_shift_groups) | **POST** /v2/shift_group/search | Search shift groups by id, line, or factory
[**set_shift_group**](ShiftsApi.md#set_shift_group) | **POST** /v2/shift_group/set | Create or update a shift group, its lines, and its shifts


# **delete_shift_group**
> DeleteShiftGroup200Response delete_shift_group(delete_shift_group_request)

Delete a shift group and its shifts

Permanently deletes the shift group with `id`, together with its
shifts. Its lines no longer have those shifts. Not reversible; find
the id with `search_shift_groups`.

Requires an organization admin token and write access to the group's
factory and lines.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.delete_shift_group200_response import DeleteShiftGroup200Response
from oden.models.delete_shift_group_request import DeleteShiftGroupRequest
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
    api_instance = oden.ShiftsApi(api_client)
    delete_shift_group_request = {"id":42} # DeleteShiftGroupRequest | 

    try:
        # Delete a shift group and its shifts
        api_response = api_instance.delete_shift_group(delete_shift_group_request)
        print("The response of ShiftsApi->delete_shift_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ShiftsApi->delete_shift_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_shift_group_request** | [**DeleteShiftGroupRequest**](DeleteShiftGroupRequest.md)|  | 

### Return type

[**DeleteShiftGroup200Response**](DeleteShiftGroup200Response.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The shift group was deleted. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_shift_groups**
> List[ShiftGroup] search_shift_groups(search_shift_groups_request)

Search shift groups by id, line, or factory

Returns shift groups with their lines and shifts. A shift group belongs
to a factory, lists the lines it applies to and the ISO weekdays it
covers (1 = Monday through 7 = Sunday), and contains shifts: named
blocks of time with a start hour and minute and a length in minutes,
in the factory's `timezone`.

Supply one of:
- `id`: one shift group.
- `line` (by `id`, or by `name` plus `factory`): the groups assigned
  to that line.
- `factory` (by `id` or `name`): every group in the factory, including
  groups assigned to no lines.

`name` narrows the result to an exact group name. Returns an empty
list when nothing matches (an unknown `id` is a 404).

Requires read access to the line, or to the factory.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.search_shift_groups_request import SearchShiftGroupsRequest
from oden.models.shift_group import ShiftGroup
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
    api_instance = oden.ShiftsApi(api_client)
    search_shift_groups_request = {"factory":{"name":"Factory A"}} # SearchShiftGroupsRequest | 

    try:
        # Search shift groups by id, line, or factory
        api_response = api_instance.search_shift_groups(search_shift_groups_request)
        print("The response of ShiftsApi->search_shift_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ShiftsApi->search_shift_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_shift_groups_request** | [**SearchShiftGroupsRequest**](SearchShiftGroupsRequest.md)|  | 

### Return type

[**List[ShiftGroup]**](ShiftGroup.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching shift groups, ordered by id. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_shift_group**
> ShiftGroup set_shift_group(shift_group)

Create or update a shift group, its lines, and its shifts

Creates or updates a shift group in a factory, including the lines it
applies to and the shifts it contains. Omitted fields keep their
current value.

**Which group**: with `id`, that group is updated; `factory` may be
omitted, and if given must be the group's factory (a group cannot be
moved). Without `id`, `factory` is required and the group is found by
`name` in that factory: if one exists it is updated, otherwise a new
group is created, which needs `name` and `days`. Repeating a create is
therefore safe.

**lines**: when given, replaces the group's lines (an empty list
removes them all). Each entry is a line of the group's factory, by
`id` or `name`; other line fields are ignored.

**shifts**: when given, is the group's complete list of shifts. An
entry with `id`, or with the `name` of an existing shift of the group,
updates that shift (its omitted fields are kept); any other entry
creates a shift and needs `name`, `start_hour` and `length_minutes`.
Existing shifts not in the list are deleted, so `[]` removes them
all. Shift names must be unique within the group and at most one
shift may be `first_shift`.

`days` are ISO weekdays, 1 = Monday through 7 = Sunday. A line can
belong to at most one `primary` group, so a primary group cannot take
a line that is already in another primary group (400).

Renaming a group onto the name of another group in the same factory
is a 409.

Requires an organization admin token and write access to the factory
and to every line the group applies to before or after the change.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.shift_group import ShiftGroup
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
    api_instance = oden.ShiftsApi(api_client)
    shift_group = {"factory":{"name":"Factory A"},"name":"Weekday Shifts","days":[1,2,3,4,5],"primary":true,"lines":[{"name":"Line 01"},{"name":"Line 02"}],"shifts":[{"name":"Day","start_hour":6,"length_minutes":720,"first_shift":true},{"name":"Night","start_hour":18,"length_minutes":720}]} # ShiftGroup | 

    try:
        # Create or update a shift group, its lines, and its shifts
        api_response = api_instance.set_shift_group(shift_group)
        print("The response of ShiftsApi->set_shift_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ShiftsApi->set_shift_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **shift_group** | [**ShiftGroup**](ShiftGroup.md)|  | 

### Return type

[**ShiftGroup**](ShiftGroup.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The shift group after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

