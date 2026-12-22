# oden.ScrapYieldDataApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_scrap_yield**](ScrapYieldDataApi.md#delete_scrap_yield) | **POST** /v2/scrap_yield/delete | Delete a scrap/yield record
[**delete_scrap_yield_schema**](ScrapYieldDataApi.md#delete_scrap_yield_schema) | **POST** /v2/scrap_yield_schema/delete | Delete a factory&#39;s scrap/yield schema
[**search_scrap_codes**](ScrapYieldDataApi.md#search_scrap_codes) | **POST** /v2/scrap_code/search | Search a factory&#39;s scrap codes
[**search_scrap_yield**](ScrapYieldDataApi.md#search_scrap_yield) | **POST** /v2/scrap_yield/search | Search scrap/yield records
[**search_scrap_yield_schemas**](ScrapYieldDataApi.md#search_scrap_yield_schemas) | **POST** /v2/scrap_yield_schema/search | Get a factory&#39;s scrap/yield schema
[**set_scrap_codes**](ScrapYieldDataApi.md#set_scrap_codes) | **POST** /v2/scrap_codes/set | Create scrap codes for a factory
[**set_scrap_yield**](ScrapYieldDataApi.md#set_scrap_yield) | **POST** /v2/scrap_yield/set | Create or update a scrap/yield record
[**set_scrap_yield_schema**](ScrapYieldDataApi.md#set_scrap_yield_schema) | **POST** /v2/scrap_yield_schema/set | Create or update a factory&#39;s scrap/yield schema


# **delete_scrap_yield**
> delete_scrap_yield(search_scrap_yield_request)

Delete a scrap/yield record

Deletes Scrap Yield record by ID and line


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.search_scrap_yield_request import SearchScrapYieldRequest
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
    api_instance = oden.ScrapYieldDataApi(api_client)
    search_scrap_yield_request = {"data":{"id":"16a8fa1f-ba0a-4040-81c9-ac4dd054bdbb"},"interval":{"line":{"name":"Line 01","factory":{"name":"Factory A"}}}} # SearchScrapYieldRequest | 

    try:
        # Delete a scrap/yield record
        api_instance.delete_scrap_yield(search_scrap_yield_request)
    except Exception as e:
        print("Exception when calling ScrapYieldDataApi->delete_scrap_yield: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_scrap_yield_request** | [**SearchScrapYieldRequest**](SearchScrapYieldRequest.md)|  | 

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
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**404** | Entity not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_scrap_yield_schema**
> ScrapYieldSchema delete_scrap_yield_schema(scrap_yield_schema)

Delete a factory's scrap/yield schema

Deletes the factory's scrap/yield schema, identified by `factory` or by
schema `id`. Scrap/yield records already sent are kept, but the factory
has no schema to read new ones until another is set. Returns the
deleted schema; deleting a factory with no schema is a 404.

Requires an organization admin token and write access to the factory.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.scrap_yield_schema import ScrapYieldSchema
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
    api_instance = oden.ScrapYieldDataApi(api_client)
    scrap_yield_schema = {"factory":{"name":"Factory A"}} # ScrapYieldSchema | 

    try:
        # Delete a factory's scrap/yield schema
        api_response = api_instance.delete_scrap_yield_schema(scrap_yield_schema)
        print("The response of ScrapYieldDataApi->delete_scrap_yield_schema:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScrapYieldDataApi->delete_scrap_yield_schema: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scrap_yield_schema** | [**ScrapYieldSchema**](ScrapYieldSchema.md)|  | 

### Return type

[**ScrapYieldSchema**](ScrapYieldSchema.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The deleted schema. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_scrap_codes**
> List[ScrapCode] search_scrap_codes(search_scrap_codes_request)

Search a factory's scrap codes

Lists the scrap codes (scrap reasons) defined for a factory, sorted by
`code`. `factory` is required; optionally filter by exact `code` or
`display_name`. Returns an empty list when nothing matches.

Requires read access to the factory.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.scrap_code import ScrapCode
from oden.models.search_scrap_codes_request import SearchScrapCodesRequest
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
    api_instance = oden.ScrapYieldDataApi(api_client)
    search_scrap_codes_request = {"factory":{"name":"Factory A"}} # SearchScrapCodesRequest | 

    try:
        # Search a factory's scrap codes
        api_response = api_instance.search_scrap_codes(search_scrap_codes_request)
        print("The response of ScrapYieldDataApi->search_scrap_codes:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScrapYieldDataApi->search_scrap_codes: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_scrap_codes_request** | [**SearchScrapCodesRequest**](SearchScrapCodesRequest.md)|  | 

### Return type

[**List[ScrapCode]**](ScrapCode.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching scrap codes. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_scrap_yield**
> search_scrap_yield(search_scrap_yield_request)

Search scrap/yield records

Searches for scrap/yield records for a given Interval


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.search_scrap_yield_request import SearchScrapYieldRequest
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
    api_instance = oden.ScrapYieldDataApi(api_client)
    search_scrap_yield_request = {"interval":{"id":"178b9a1ec20","line":{"name":"Line 01","factory":{"name":"Factory A"}},"type":{"name":"BATCH"}},"data":{"match":"ALL"}} # SearchScrapYieldRequest | 

    try:
        # Search scrap/yield records
        api_instance.search_scrap_yield(search_scrap_yield_request)
    except Exception as e:
        print("Exception when calling ScrapYieldDataApi->search_scrap_yield: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_scrap_yield_request** | [**SearchScrapYieldRequest**](SearchScrapYieldRequest.md)|  | 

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
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**404** | Entity not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_scrap_yield_schemas**
> List[ScrapYieldSchema] search_scrap_yield_schemas(scrap_yield_schema)

Get a factory's scrap/yield schema

Returns the scrap/yield schema that tells Oden how to read the
`raw_data` of scrap/yield records sent to `set_scrap_yield`. A factory
has at most one active schema.

Identify it by `factory` (by `id` or `name`) or by the schema `id`.
Searching by factory returns an empty list when the factory has no
schema; an unknown schema `id` is a 404.

Requires read access to the factory.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.scrap_yield_schema import ScrapYieldSchema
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
    api_instance = oden.ScrapYieldDataApi(api_client)
    scrap_yield_schema = {"factory":{"name":"Factory A"}} # ScrapYieldSchema | 

    try:
        # Get a factory's scrap/yield schema
        api_response = api_instance.search_scrap_yield_schemas(scrap_yield_schema)
        print("The response of ScrapYieldDataApi->search_scrap_yield_schemas:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScrapYieldDataApi->search_scrap_yield_schemas: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scrap_yield_schema** | [**ScrapYieldSchema**](ScrapYieldSchema.md)|  | 

### Return type

[**List[ScrapYieldSchema]**](ScrapYieldSchema.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The factory&#39;s schema, or an empty list if it has none. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_scrap_codes**
> List[ScrapCode] set_scrap_codes(set_scrap_codes_request)

Create scrap codes for a factory

Ensures each listed scrap code exists in the factory, creating the
missing ones. Idempotent: a code that already exists is returned as it
is, and its `display_name` is NOT changed (renaming existing codes is
not supported). Codes not in the list are left alone.

`factory` and at least one entry in `scrap_codes` are required; each
entry needs a non-empty `code`, unique within the request (at most 500
per call). The scrap code values in scrap/yield `raw_data` (see
`scrap_code_json_path` on the factory's scrap/yield schema) refer to
`code`.

Requires an organization admin token and write access to the factory.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.scrap_code import ScrapCode
from oden.models.set_scrap_codes_request import SetScrapCodesRequest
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
    api_instance = oden.ScrapYieldDataApi(api_client)
    set_scrap_codes_request = {"factory":{"name":"Factory A"},"scrap_codes":[{"code":"101","display_name":"Edge trim"},{"code":"102","display_name":"Contamination"}]} # SetScrapCodesRequest | 

    try:
        # Create scrap codes for a factory
        api_response = api_instance.set_scrap_codes(set_scrap_codes_request)
        print("The response of ScrapYieldDataApi->set_scrap_codes:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScrapYieldDataApi->set_scrap_codes: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_scrap_codes_request** | [**SetScrapCodesRequest**](SetScrapCodesRequest.md)|  | 

### Return type

[**List[ScrapCode]**](ScrapCode.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Every requested code as stored, in request order. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_scrap_yield**
> set_scrap_yield(set_scrap_yield_request, pattern=pattern)

Create or update a scrap/yield record

Uploads scrap or yield raw data.

Notes:

- If `id` is provided the existing Scrap/Yield record will be updated.

- If `id` is omitted a new Scrap/Yield record will be created.

- The scrap yield for an interval is an aggregate of all scrap yield raw data records associated with that interval
    - Therefore, multiple scrap yield records can exist for a single interval, each contributing to the "aggregate" (i.e. sum total) scrap/yield of that interval

- Changing an aggregate can be done by either adding another record with an offset, or updating an existing record.
    - Example: If you have 3 scrap records in an interval: 50 50 50 = 150 and want to make the aggregate 100 for a given interval, either update one of the existing scrap records from 50 -> 0, or add a new one with value -50

- Duplicate keys should be avoided, see Schema docs above for details.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.set_scrap_yield_request import SetScrapYieldRequest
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
    api_instance = oden.ScrapYieldDataApi(api_client)
    set_scrap_yield_request = {"data":{"raw_data":{"scrap":100,"yield":50},"timestamp":"2022-06-15T08:00:00Z"},"interval":{"id":"178b9a1ec20","line":{"name":"Line 01","factory":{"name":"Factory A"}},"type":{"name":"BATCH"}}} # SetScrapYieldRequest | 
    pattern = exact # str | Optional pattern type to use for matching: - `exact` for exact match - `contains` for the string to be contained in the query - `regex` to match based on a regular expression  (optional) (default to exact)

    try:
        # Create or update a scrap/yield record
        api_instance.set_scrap_yield(set_scrap_yield_request, pattern=pattern)
    except Exception as e:
        print("Exception when calling ScrapYieldDataApi->set_scrap_yield: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_scrap_yield_request** | [**SetScrapYieldRequest**](SetScrapYieldRequest.md)|  | 
 **pattern** | **str**| Optional pattern type to use for matching: - &#x60;exact&#x60; for exact match - &#x60;contains&#x60; for the string to be contained in the query - &#x60;regex&#x60; to match based on a regular expression  | [optional] [default to exact]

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
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**404** | Entity not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_scrap_yield_schema**
> ScrapYieldSchema set_scrap_yield_schema(scrap_yield_schema)

Create or update a factory's scrap/yield schema

Configures how scrap/yield `raw_data` is read for a factory. A factory
has at most one schema, so this is an upsert keyed on the factory.

- `scrap_json_path` / `yield_json_path`: the top-level key in
  `raw_data` holding the scrap / yield amount, e.g. `scrap` for
  `{"scrap": 12.5, "yield": 300}`. This is a plain key name, not a
  JSONPath expression (no `$.`), and nested keys are not supported.
- `scrap_code_json_path`: optional top-level key holding the scrap code
  (reason); send an empty string to clear it.
- `scrap_conversion_factor` / `yield_conversion_factor`: multipliers
  (greater than 0) applied to the raw amounts.
- `scrap_unit` / `yield_unit`: the unit of the converted amounts, by
  `id`. Unit ids are not validated against the unit catalog.

**Create** (the factory has no schema yet): `factory` and every field
above except `scrap_code_json_path` are required.

**Update** (the factory already has a schema, or `id` is given): fields
you omit keep their current value. A schema cannot be moved to another
factory. Sending the current values again is a no-op.

Requires an organization admin token and write access to the factory.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.scrap_yield_schema import ScrapYieldSchema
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
    api_instance = oden.ScrapYieldDataApi(api_client)
    scrap_yield_schema = {"factory":{"name":"Factory A"},"scrap_json_path":"scrap","scrap_conversion_factor":1,"scrap_unit":{"id":13},"yield_json_path":"yield","yield_conversion_factor":1,"yield_unit":{"id":13},"scrap_code_json_path":"scrap_code"} # ScrapYieldSchema | 

    try:
        # Create or update a factory's scrap/yield schema
        api_response = api_instance.set_scrap_yield_schema(scrap_yield_schema)
        print("The response of ScrapYieldDataApi->set_scrap_yield_schema:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScrapYieldDataApi->set_scrap_yield_schema: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scrap_yield_schema** | [**ScrapYieldSchema**](ScrapYieldSchema.md)|  | 

### Return type

[**ScrapYieldSchema**](ScrapYieldSchema.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The schema after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

