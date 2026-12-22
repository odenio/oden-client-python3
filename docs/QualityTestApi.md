# oden.QualityTestApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**bulk_delete_quality_tests**](QualityTestApi.md#bulk_delete_quality_tests) | **POST** /v2/quality_tests/delete | Delete multiple quality tests
[**delete_quality_test**](QualityTestApi.md#delete_quality_test) | **POST** /v2/quality_test/delete | Delete a quality test
[**search_quality_schemas**](QualityTestApi.md#search_quality_schemas) | **POST** /v2/quality_schema/search | Search quality schemas for a factory
[**search_quality_tests**](QualityTestApi.md#search_quality_tests) | **POST** /v2/quality_test/search | Search quality tests
[**set_quality_schema**](QualityTestApi.md#set_quality_schema) | **POST** /v2/quality_schema/set | Create or update an offline quality schema
[**set_quality_test**](QualityTestApi.md#set_quality_test) | **POST** /v2/quality_test/set | Create or update a quality test result


# **bulk_delete_quality_tests**
> bulk_delete_quality_tests(bulk_delete_quality_tests_request)

Delete multiple quality tests

Bulk deletes quality tests, either:
- All quality tests on a given `line` whose `timsetamp` is between `start_time` and `end_time`
OR
- All quality tests whose `id` is supplied

It will do one or the other, with a bias for `id`'s if both are supplied.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.bulk_delete_quality_tests_request import BulkDeleteQualityTestsRequest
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
    api_instance = oden.QualityTestApi(api_client)
    bulk_delete_quality_tests_request = oden.BulkDeleteQualityTestsRequest() # BulkDeleteQualityTestsRequest | 

    try:
        # Delete multiple quality tests
        api_instance.bulk_delete_quality_tests(bulk_delete_quality_tests_request)
    except Exception as e:
        print("Exception when calling QualityTestApi->bulk_delete_quality_tests: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **bulk_delete_quality_tests_request** | [**BulkDeleteQualityTestsRequest**](BulkDeleteQualityTestsRequest.md)|  | 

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

# **delete_quality_test**
> delete_quality_test(quality_test)

Delete a quality test

Searches for uniqueQuality Test by:

- `id`

OR

- `interval` (of type `RUN` or `BATCH`)*

*This only work if there is a single quality test record for the interval.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.quality_test import QualityTest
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
    api_instance = oden.QualityTestApi(api_client)
    quality_test = {"id":"16a8fa1f-ba0a-4040-81c9-ac4dd054bdbb","match":"unique"} # QualityTest | 

    try:
        # Delete a quality test
        api_instance.delete_quality_test(quality_test)
    except Exception as e:
        print("Exception when calling QualityTestApi->delete_quality_test: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **quality_test** | [**QualityTest**](QualityTest.md)|  | 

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

# **search_quality_schemas**
> search_quality_schemas(quality_schema)

Search quality schemas for a factory

Searches for Quality Schema[s] by:

- `factory`


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.quality_schema import QualitySchema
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
    api_instance = oden.QualityTestApi(api_client)
    quality_schema = {"factory":{"name":"Factory A"}} # QualitySchema | 

    try:
        # Search quality schemas for a factory
        api_instance.search_quality_schemas(quality_schema)
    except Exception as e:
        print("Exception when calling QualityTestApi->search_quality_schemas: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **quality_schema** | [**QualitySchema**](QualitySchema.md)|  | 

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

# **search_quality_tests**
> search_quality_tests(quality_test)

Search quality tests

Searches for Quality Test[s] by:

- `id`

OR

- `interval` (of type `RUN` or `BATCH`)


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.quality_test import QualityTest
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
    api_instance = oden.QualityTestApi(api_client)
    quality_test = {"id":"16a8fa1f-ba0a-4040-81c9-ac4dd054bdbb","match":"unique"} # QualityTest | 

    try:
        # Search quality tests
        api_instance.search_quality_tests(quality_test)
    except Exception as e:
        print("Exception when calling QualityTestApi->search_quality_tests: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **quality_test** | [**QualityTest**](QualityTest.md)|  | 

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

# **set_quality_schema**
> QualitySchema set_quality_schema(quality_schema)

Create or update an offline quality schema

Creates or updates a quality schema, which defines the fields of the
offline quality (lab) test results sent to `set_quality_test`. A factory
can have several schemas; tests reference one by its `id`.

`schema` is a JSON array (or a string containing one) of field
definitions, each an object with:
- `name` (required, unique): the key in the test results
- `type` (required): one of `string`, `integer`, `float`, `bool`,
  `object`, `array`
- `label`: display name; `required`, `identifier`: booleans
  (`identifier` fields together identify a test)

**Create** (no `id`): `factory` and `schema` are required. If the
factory already has a schema with the same `schema` and `description`,
that one is returned instead of creating a duplicate.

**Update** (with `id`, the stringified integer returned on create):
`factory` is still required and must be the schema's factory. Fields
you omit keep their current value.

Requires an organization admin token and write access to the factory.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.quality_schema import QualitySchema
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
    api_instance = oden.QualityTestApi(api_client)
    quality_schema = {"factory":{"name":"Factory A"},"description":"Tensile tests","schema":[{"name":"sample_id","type":"string","label":"Sample ID","required":true,"identifier":true},{"name":"tensile_strength","type":"float","label":"Tensile Strength"}]} # QualitySchema | 

    try:
        # Create or update an offline quality schema
        api_response = api_instance.set_quality_schema(quality_schema)
        print("The response of QualityTestApi->set_quality_schema:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling QualityTestApi->set_quality_schema: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **quality_schema** | [**QualitySchema**](QualitySchema.md)|  | 

### Return type

[**QualitySchema**](QualitySchema.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The quality schema after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_quality_test**
> set_quality_test(quality_test)

Create or update a quality test result

Create or update a Quality Test record:
- To update `id` must be supplied. Only the supplied fields will be updated, the rest will remain unchanged.
- If `id` is not supplied, a new `quality_test_record` will be created.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.quality_test import QualityTest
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
    api_instance = oden.QualityTestApi(api_client)
    quality_test = {"interval":{"id":"178a61c0f00","line":{"factory":{"id":"e32d004e-ce8b-40bf-bbc1-14fd907d2f47"},"name":"Line 01"},"type":{"id":"e07da9a8-f2fd-480c-a315-d4c84fcac08c","name":"BATCH"}},"quality_schema":{"id":"66"},"raw_data":{"fdr":"test string 3","impedance":6.789,"test_length":10,"test_rl":"test string"},"timestamp":"2022-02-18T16:28:04Z"} # QualityTest | 

    try:
        # Create or update a quality test result
        api_instance.set_quality_test(quality_test)
    except Exception as e:
        print("Exception when calling QualityTestApi->set_quality_test: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **quality_test** | [**QualityTest**](QualityTest.md)|  | 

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

