# oden.LineAttributesApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_attribute_type**](LineAttributesApi.md#delete_attribute_type) | **POST** /v2/attribute_type/delete | Delete a line attribute type
[**delete_line_attributes**](LineAttributesApi.md#delete_line_attributes) | **POST** /v2/line_attributes/delete | Remove attribute values from a line
[**search_attribute_types**](LineAttributesApi.md#search_attribute_types) | **POST** /v2/attribute_type/search | Search line attribute types
[**search_line_attributes**](LineAttributesApi.md#search_line_attributes) | **POST** /v2/line_attributes/search | Get the attribute values set on lines
[**search_lines_by_attribute**](LineAttributesApi.md#search_lines_by_attribute) | **POST** /v2/line/search_by_attributes | Find lines by attribute value
[**set_attribute_type**](LineAttributesApi.md#set_attribute_type) | **POST** /v2/attribute_type/set | Create or update a line attribute type
[**set_line_attributes**](LineAttributesApi.md#set_line_attributes) | **POST** /v2/line_attributes/set | Set attribute values on a line


# **delete_attribute_type**
> AttributeType delete_attribute_type(attribute_type)

Delete a line attribute type

Deletes a line attribute type identified by `id` or by `name` (`id` wins when
both are sent). Its values are deleted with it, and every line tagged with
one of them loses that tag. Returns the type as it was before deletion.
Deleting a type that does not exist (or was already deleted) is a 404.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.attribute_type import AttributeType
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
    api_instance = oden.LineAttributesApi(api_client)
    attribute_type = {"id":"6f1c2f0e-6a43-4b1e-9d55-3b3f5b0f2a11"} # AttributeType | 

    try:
        # Delete a line attribute type
        api_response = api_instance.delete_attribute_type(attribute_type)
        print("The response of LineAttributesApi->delete_attribute_type:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LineAttributesApi->delete_attribute_type: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **attribute_type** | [**AttributeType**](AttributeType.md)|  | 

### Return type

[**AttributeType**](AttributeType.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The deleted attribute type. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_line_attributes**
> SearchLineAttributes200ResponseInner delete_line_attributes(delete_line_attributes_request)

Remove attribute values from a line

Removes the listed attribute values from one `line` (required; by `id`, or
`name` plus `factory`). `attributes` is required and needs at least one entry,
each an attribute type (by `id` or `name`) and a `value` that type allows.
Removing a value the line does not carry is a no-op, so the call is
idempotent. The attribute types and their values are not changed. Returns the
line's complete attribute set after the change.

Requires an organization admin token and write permission on the line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.delete_line_attributes_request import DeleteLineAttributesRequest
from oden.models.search_line_attributes200_response_inner import SearchLineAttributes200ResponseInner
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
    api_instance = oden.LineAttributesApi(api_client)
    delete_line_attributes_request = {"line":{"id":"1b7c0d5e-2a9f-4f43-8f4e-5f8e7a2c9d10"},"attributes":[{"attribute_type":{"name":"Process Type"},"value":"Extrusion"}]} # DeleteLineAttributesRequest | 

    try:
        # Remove attribute values from a line
        api_response = api_instance.delete_line_attributes(delete_line_attributes_request)
        print("The response of LineAttributesApi->delete_line_attributes:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LineAttributesApi->delete_line_attributes: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_line_attributes_request** | [**DeleteLineAttributesRequest**](DeleteLineAttributesRequest.md)|  | 

### Return type

[**SearchLineAttributes200ResponseInner**](SearchLineAttributes200ResponseInner.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The line&#39;s attributes after the change. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_attribute_types**
> List[AttributeType] search_attribute_types(set_calculated_metric_request_machine)

Search line attribute types

Lists the line attribute types defined for your organization, each with the
values it allows. A line attribute type (for example "Process Type" with values
"Extrusion" and "Molding") classifies lines; use `set_line_attributes` to tag
a line with one of its values and `search_lines_by_attribute` to find lines by
value.

Filter by `id` or exact `name`; send `{}` to list every type. The result is
always an array, empty when nothing matches. Sorted by name.

Line attribute types are not product attributes: for those use
`search_product_attributes`.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.attribute_type import AttributeType
from oden.models.set_calculated_metric_request_machine import SetCalculatedMetricRequestMachine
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
    api_instance = oden.LineAttributesApi(api_client)
    set_calculated_metric_request_machine = {} # SetCalculatedMetricRequestMachine | 

    try:
        # Search line attribute types
        api_response = api_instance.search_attribute_types(set_calculated_metric_request_machine)
        print("The response of LineAttributesApi->search_attribute_types:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LineAttributesApi->search_attribute_types: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_calculated_metric_request_machine** | [**SetCalculatedMetricRequestMachine**](SetCalculatedMetricRequestMachine.md)|  | 

### Return type

[**List[AttributeType]**](AttributeType.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching attribute types. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_line_attributes**
> List[SearchLineAttributes200ResponseInner] search_line_attributes(search_line_attributes_request)

Get the attribute values set on lines

Returns the attribute values currently set on each of the given `lines`
(required, at least one). Identify each line by `id`, or by `name` plus
`factory`, as in `search_lines`; each entry must resolve to exactly one line.
Returns one entry per line, in request order, with an
empty `attributes` list for a line that has none. Requires read permission on
every line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.search_line_attributes200_response_inner import SearchLineAttributes200ResponseInner
from oden.models.search_line_attributes_request import SearchLineAttributesRequest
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
    api_instance = oden.LineAttributesApi(api_client)
    search_line_attributes_request = {"lines":[{"id":"1b7c0d5e-2a9f-4f43-8f4e-5f8e7a2c9d10"}]} # SearchLineAttributesRequest | 

    try:
        # Get the attribute values set on lines
        api_response = api_instance.search_line_attributes(search_line_attributes_request)
        print("The response of LineAttributesApi->search_line_attributes:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LineAttributesApi->search_line_attributes: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_line_attributes_request** | [**SearchLineAttributesRequest**](SearchLineAttributesRequest.md)|  | 

### Return type

[**List[SearchLineAttributes200ResponseInner]**](SearchLineAttributes200ResponseInner.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The attributes of each requested line. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_lines_by_attribute**
> List[Line] search_lines_by_attribute(search_lines_by_attribute_request)

Find lines by attribute value

Returns the visible lines of your organization whose attribute values match
`conditions` (required, at least one). Each condition names an attribute type
(by `id` or `name`), a `value` that type allows, and an `operator`: `equal`
(default, the line carries the value) or `not_equal` (it does not).
`combiner` joins the conditions: `and` (default, every condition holds) or
`or` (at least one holds).

Lines you cannot read are left out. Returns an empty array when nothing
matches; an unknown attribute type is 404 and a value the type does not allow
is 400. Sorted by line name.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.line import Line
from oden.models.search_lines_by_attribute_request import SearchLinesByAttributeRequest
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
    api_instance = oden.LineAttributesApi(api_client)
    search_lines_by_attribute_request = {"conditions":[{"attribute_type":{"name":"Process Type"},"value":"Extrusion"}]} # SearchLinesByAttributeRequest | 

    try:
        # Find lines by attribute value
        api_response = api_instance.search_lines_by_attribute(search_lines_by_attribute_request)
        print("The response of LineAttributesApi->search_lines_by_attribute:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LineAttributesApi->search_lines_by_attribute: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_lines_by_attribute_request** | [**SearchLinesByAttributeRequest**](SearchLinesByAttributeRequest.md)|  | 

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
**200** | The matching lines. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_attribute_type**
> AttributeType set_attribute_type(attribute_type)

Create or update a line attribute type

**Create** (no `id`): `name` is required; `values` is the optional list of
allowed values. Creating a type whose `name` already exists in your
organization returns the existing type unchanged when `values` is omitted or
lists exactly the same values (so a retry is safe), and 409 otherwise; update
it by `id` instead.

**Update** (with `id`): `name` renames the type (409 if another type already
has that name). `values`, when present, is the complete new list of allowed
values: values not in it are removed, and every line tagged with a removed
value loses that tag. Omit `values` to keep them unchanged. `values: []` is
rejected; delete the type instead. Values are case-sensitive and must be
unique and non-empty.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.attribute_type import AttributeType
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
    api_instance = oden.LineAttributesApi(api_client)
    attribute_type = {"name":"Process Type","values":["Extrusion","Molding"]} # AttributeType | 

    try:
        # Create or update a line attribute type
        api_response = api_instance.set_attribute_type(attribute_type)
        print("The response of LineAttributesApi->set_attribute_type:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LineAttributesApi->set_attribute_type: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **attribute_type** | [**AttributeType**](AttributeType.md)|  | 

### Return type

[**AttributeType**](AttributeType.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The attribute type after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_line_attributes**
> SearchLineAttributes200ResponseInner set_line_attributes(set_line_attributes_request)

Set attribute values on a line

Sets attribute values on one `line` (required; by `id`, or `name` plus
`factory`). Each entry of `attributes` names an attribute type (by `id` or
`name`) of the line's organization and one of that type's allowed `values`;
the type and value must already exist (create them with
`set_attribute_type`). A line may carry several values of the same type.

`mode` decides what happens to values already on the line:
- `replace_types` (default): for each attribute type mentioned in
  `attributes`, the line's values of that type become exactly the ones sent;
  values of types not mentioned are kept. Setting "Process Type" does not drop
  an existing "Region".
- `replace_all`: `attributes` is the line's complete new set; every current
  value not in it is removed. `attributes: []` clears the line.
- `add`: the values are added; nothing is removed.

Every mode is idempotent. Unknown or other-organization attribute types are
404, values a type does not allow are 400 (the error lists the allowed
values), and nothing is written in either case. Returns the line's complete
attribute set after the change.

Requires an organization admin token and write permission on the line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.search_line_attributes200_response_inner import SearchLineAttributes200ResponseInner
from oden.models.set_line_attributes_request import SetLineAttributesRequest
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
    api_instance = oden.LineAttributesApi(api_client)
    set_line_attributes_request = {"line":{"id":"1b7c0d5e-2a9f-4f43-8f4e-5f8e7a2c9d10"},"attributes":[{"attribute_type":{"name":"Process Type"},"value":"Extrusion"}]} # SetLineAttributesRequest | 

    try:
        # Set attribute values on a line
        api_response = api_instance.set_line_attributes(set_line_attributes_request)
        print("The response of LineAttributesApi->set_line_attributes:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LineAttributesApi->set_line_attributes: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_line_attributes_request** | [**SetLineAttributesRequest**](SetLineAttributesRequest.md)|  | 

### Return type

[**SearchLineAttributes200ResponseInner**](SearchLineAttributes200ResponseInner.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The line&#39;s attributes after the change. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

