# oden.MachineGroupsApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**search_devices**](MachineGroupsApi.md#search_devices) | **POST** /v2/device/search | Search devices
[**search_factories**](MachineGroupsApi.md#search_factories) | **POST** /v2/factory/search | Search factories
[**search_lines**](MachineGroupsApi.md#search_lines) | **POST** /v2/line/search | Search production lines
[**search_machines**](MachineGroupsApi.md#search_machines) | **POST** /v2/machine/search | List the machines on a line
[**set_device**](MachineGroupsApi.md#set_device) | **POST** /v2/device/set | Create or update a device
[**set_factory**](MachineGroupsApi.md#set_factory) | **POST** /v2/factory/set | Create or update a factory
[**set_line**](MachineGroupsApi.md#set_line) | **POST** /v2/line/set | Create or update a production line
[**set_machine**](MachineGroupsApi.md#set_machine) | **POST** /v2/machine/set | Create or update a machine on a line


# **search_devices**
> List[Device] search_devices(search_devices_request)

Search devices

Returns devices (the data sources machines read tags from) in your
organization. Filter by `id`, by `factory` (by `id` or `name`), or by
`display_name`; omit all to list every device you can read. Devices in
factories you cannot read are left out of an unfiltered listing.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.device import Device
from oden.models.search_devices_request import SearchDevicesRequest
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
    api_instance = oden.MachineGroupsApi(api_client)
    search_devices_request = {"factory":{"name":"Factory A"}} # SearchDevicesRequest | 

    try:
        # Search devices
        api_response = api_instance.search_devices(search_devices_request)
        print("The response of MachineGroupsApi->search_devices:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MachineGroupsApi->search_devices: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_devices_request** | [**SearchDevicesRequest**](SearchDevicesRequest.md)|  | 

### Return type

[**List[Device]**](Device.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching devices; an empty list when none match. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_factories**
> List[Factory] search_factories(factory)

Search factories

Search for a specific Factory by a unique indentifier:
- `name`
- `match: unique` or omit

OR

- `id`
- `match: unique` or omit

Search for all factories:
- `match: all`


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.factory import Factory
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
    api_instance = oden.MachineGroupsApi(api_client)
    factory = {"name":"Factory A"} # Factory | 

    try:
        # Search factories
        api_response = api_instance.search_factories(factory)
        print("The response of MachineGroupsApi->search_factories:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MachineGroupsApi->search_factories: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **factory** | [**Factory**](Factory.md)|  | 

### Return type

[**List[Factory]**](Factory.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of factories. |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**404** | Entity not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_lines**
> List[Line] search_lines(line)

Search production lines

Search for specific Line by any Line identifier. Either:
- `id`
- `match: unique` or omit

OR
- `factory`
  - `name` or `id`
- line `name`
- `match: unique` or omit

Search for all Lines for a given Factory:
- `factory`
  - `name` or `id`
- `match: all`


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.line import Line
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
    api_instance = oden.MachineGroupsApi(api_client)
    line = {"match":"all","factory":{"name":"Factory A"}} # Line | 

    try:
        # Search production lines
        api_response = api_instance.search_lines(line)
        print("The response of MachineGroupsApi->search_lines:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MachineGroupsApi->search_lines: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **line** | [**Line**](Line.md)|  | 

### Return type

[**List[Line]**](Line.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of lines. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_machines**
> List[Machine] search_machines(search_machines_request)

List the machines on a line

Returns the machines on `line` (required; by `id`, or by `name` and
`factory`), each with the device it reads from. Filter by machine `id`
or `name`; omit both to list all. Requires read access to the line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.machine import Machine
from oden.models.search_machines_request import SearchMachinesRequest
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
    api_instance = oden.MachineGroupsApi(api_client)
    search_machines_request = {"line":{"name":"Line 01","factory":{"name":"Factory A"}}} # SearchMachinesRequest | 

    try:
        # List the machines on a line
        api_response = api_instance.search_machines(search_machines_request)
        print("The response of MachineGroupsApi->search_machines:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MachineGroupsApi->search_machines: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_machines_request** | [**SearchMachinesRequest**](SearchMachinesRequest.md)|  | 

### Return type

[**List[Machine]**](Machine.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching machines; an empty list when none match. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_device**
> Device set_device(set_device_request)

Create or update a device

Requires an Oden admin token. Writes the device record and its
configuration file; it does not provision cloud resources.

**Create** (no `id`): `factory` (by `id` or `name`) and `display_name`
are required. `customer_slug` and `site_slug` default to the
organization and factory names. A device with the same `display_name`
already in the factory is a 409 naming the existing id.

**Update** (with `id`): omitted, empty or zero fields keep their current
value, so `edge_address`, `port` and `batch_size` cannot be cleared.
A device never changes factory (`factory`, if sent, must be its
current factory) and its slugs cannot be changed.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.device import Device
from oden.models.set_device_request import SetDeviceRequest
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
    api_instance = oden.MachineGroupsApi(api_client)
    set_device_request = {"factory":{"name":"Factory A"},"display_name":"Factory A Kepware","edge_address":"10.0.0.12","port":49320,"batch_size":100} # SetDeviceRequest | 

    try:
        # Create or update a device
        api_response = api_instance.set_device(set_device_request)
        print("The response of MachineGroupsApi->set_device:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MachineGroupsApi->set_device: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_device_request** | [**SetDeviceRequest**](SetDeviceRequest.md)|  | 

### Return type

[**Device**](Device.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The device after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_factory**
> Factory set_factory(set_factory_request)

Create or update a factory

**Create** (no `id`): requires an Oden admin token. `name` and `timezone`
(an IANA zone such as `America/New_York`) are required; `visible`
defaults to true. The factory is created in your organization, or in
`organization_id` when given. A factory with the same `name` already in
that organization is a 409 naming the existing id, so a retried create
never makes a duplicate.

**Update** (with `id`): requires an organization admin of the factory's
organization (or an Oden admin) with write access to the factory. Fields
you omit keep their current value; send `secondary_name: ""` to clear it.
A factory never changes organization: `organization_id`, if sent on
update, must equal the factory's current organization.

Set `visible: false` to hide a factory instead of deleting it.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.factory import Factory
from oden.models.set_factory_request import SetFactoryRequest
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
    api_instance = oden.MachineGroupsApi(api_client)
    set_factory_request = {"name":"Factory A","timezone":"America/New_York"} # SetFactoryRequest | 

    try:
        # Create or update a factory
        api_response = api_instance.set_factory(set_factory_request)
        print("The response of MachineGroupsApi->set_factory:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MachineGroupsApi->set_factory: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_factory_request** | [**SetFactoryRequest**](SetFactoryRequest.md)|  | 

### Return type

[**Factory**](Factory.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The factory after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_line**
> Line set_line(set_line_request)

Create or update a production line

Requires an organization admin token (or an Oden admin).

**Create** (no `id`): `name` and `factory` (by `id`, or by `name` within
your organization) are required. The factory must belong to your
organization and you need write access to it. `visible` defaults to
true and each workflow (`workflow_runs`, `workflow_batches`,
`workflow_states`) defaults to `off`. A line with the same `name`
already in that factory is a 409 naming the existing id.

**Update** (with `id`): you need write access to the line. Fields you
omit keep their current value; send `secondary_name: ""` to clear it.
Sending a different `factory` moves the line, which is only allowed to
another factory of the same organization; a line never changes
organization.

Workflows: `auto` lets Oden's workflows create the intervals, `manual`
means they are entered by hand or through the API, `off` disables them.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.line import Line
from oden.models.set_line_request import SetLineRequest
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
    api_instance = oden.MachineGroupsApi(api_client)
    set_line_request = {"name":"Line 01","factory":{"name":"Factory A"},"workflow_runs":"manual"} # SetLineRequest | 

    try:
        # Create or update a production line
        api_response = api_instance.set_line(set_line_request)
        print("The response of MachineGroupsApi->set_line:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MachineGroupsApi->set_line: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_line_request** | [**SetLineRequest**](SetLineRequest.md)|  | 

### Return type

[**Line**](Line.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The line after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_machine**
> Machine set_machine(set_machine_request)

Create or update a machine on a line

Requires an organization admin token (or an Oden admin) and write
access to `line`, which is required (by `id`, or by `name` and
`factory`).

`device` (by `id`, or by `display_name` within the line's factory) is
the device the machine reads from; it must be in the same factory as
the line.

**Create** (no `id`): `name` and `device` are required. A machine with
the same `name` already on the line is a 409 naming the existing id.

**Update** (with `id`): the machine must belong to the same
organization as `line`. Omitted `name` and `device` keep their current
value. If `line` differs from the machine's current line the machine
moves there, which also needs write access to the current line.
Switching to a device with a different tag schema is refused.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.machine import Machine
from oden.models.set_machine_request import SetMachineRequest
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
    api_instance = oden.MachineGroupsApi(api_client)
    set_machine_request = {"line":{"name":"Line 01","factory":{"name":"Factory A"}},"name":"Extruder","device":{"display_name":"Factory A Kepware"}} # SetMachineRequest | 

    try:
        # Create or update a machine on a line
        api_response = api_instance.set_machine(set_machine_request)
        print("The response of MachineGroupsApi->set_machine:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MachineGroupsApi->set_machine: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_machine_request** | [**SetMachineRequest**](SetMachineRequest.md)|  | 

### Return type

[**Machine**](Machine.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The machine after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

