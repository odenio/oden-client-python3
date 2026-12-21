# oden.ProcessAIApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_process_ai_config**](ProcessAIApi.md#get_process_ai_config) | **POST** /v2/process_ai_config/search | Get the Process AI config for a line
[**search_process_ai_config_revisions**](ProcessAIApi.md#search_process_ai_config_revisions) | **POST** /v2/process_ai_config_revisions/search | List revisions of a line&#39;s Process AI config
[**set_process_ai_config**](ProcessAIApi.md#set_process_ai_config) | **POST** /v2/process_ai_config/set | Save and publish a line&#39;s Process AI config


# **get_process_ai_config**
> ProcessAIConfig get_process_ai_config(get_process_ai_config_request)

Get the Process AI config for a line

Returns the current (latest revision) Process AI configuration for one
line. Identify the line by `id`, or by `name` plus `factory`.

`config` is the full configuration document the Platform UI edits:
`stages[]` (each with `stageId`, `stageName`, `stageStatusOQL`,
`processMetrics[]`, `recommendation`, `stablePeriods`,
`currentConditions`), `monitorValues[]`, `footerValues[]`,
`variables[]`, `valueCapture`, `version` and `description`.

`revision` is the number to pass back to `set_process_ai_config` for
optimistic concurrency. A line that only has a legacy (v1) config is
returned converted to the stage-based format, with no `revision` or
`frontend_config_id`; saving it creates the first stage-based revision.

Returns 404 when the line does not exist, belongs to another
organization, or has no Process AI config. Requires read permission
on the line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.get_process_ai_config_request import GetProcessAiConfigRequest
from oden.models.process_ai_config import ProcessAIConfig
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
    api_instance = oden.ProcessAIApi(api_client)
    get_process_ai_config_request = {"line":{"id":"9b2f6a5e-3c1d-4f7a-8e2b-1a2b3c4d5e6f"}} # GetProcessAiConfigRequest | 

    try:
        # Get the Process AI config for a line
        api_response = api_instance.get_process_ai_config(get_process_ai_config_request)
        print("The response of ProcessAIApi->get_process_ai_config:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProcessAIApi->get_process_ai_config: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **get_process_ai_config_request** | [**GetProcessAiConfigRequest**](GetProcessAiConfigRequest.md)|  | 

### Return type

[**ProcessAIConfig**](ProcessAIConfig.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The current Process AI config for the line. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_process_ai_config_revisions**
> List[ProcessAIConfig] search_process_ai_config_revisions(search_process_ai_config_revisions_request)

List revisions of a line's Process AI config

Returns the revision history of a line's stage-based Process AI config,
newest first, including the full `config` of each revision, when it
became active (`valid_from`), when it was superseded (`valid_to`,
absent for the current revision) and who saved it.

`limit` caps how many revisions are returned (default 10, maximum 50).
To roll back, pass an older revision's `config` to
`set_process_ai_config` with the current `revision`.

Returns 404 when the line does not exist or belongs to another
organization, and an empty list when the line has no stage-based
config. Requires read permission on the line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.process_ai_config import ProcessAIConfig
from oden.models.search_process_ai_config_revisions_request import SearchProcessAiConfigRevisionsRequest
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
    api_instance = oden.ProcessAIApi(api_client)
    search_process_ai_config_revisions_request = {"line":{"id":"9b2f6a5e-3c1d-4f7a-8e2b-1a2b3c4d5e6f"},"limit":5} # SearchProcessAiConfigRevisionsRequest | 

    try:
        # List revisions of a line's Process AI config
        api_response = api_instance.search_process_ai_config_revisions(search_process_ai_config_revisions_request)
        print("The response of ProcessAIApi->search_process_ai_config_revisions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProcessAIApi->search_process_ai_config_revisions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_process_ai_config_revisions_request** | [**SearchProcessAiConfigRevisionsRequest**](SearchProcessAiConfigRevisionsRequest.md)|  | 

### Return type

[**List[ProcessAIConfig]**](ProcessAIConfig.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Revisions of the line&#39;s Process AI config, newest first. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_process_ai_config**
> ProcessAIConfig set_process_ai_config(set_process_ai_config_request)

Save and publish a line's Process AI config

Replaces the whole Process AI config of a line with `config` and
publishes it, exactly as Save + Publish in the Platform UI does. Read
the current config with `get_process_ai_config`, edit it, and send the
full document back; fields you leave out of `config` are not kept.
`config` must be a JSON object; only the parts the save acts on
(`stages`, `processMetrics[].metricGroupId`, `stageStatusOQL`,
`variables`) are validated.

Creates the line's config if it has none, otherwise writes a new
revision. Pass the `revision` you read to fail with 409 instead of
overwriting a newer save; omit it to write unconditionally (and when
the line has no config yet).

Saving also, in one transaction:
- ensures the `process_ai_active_recommendation` and `Operator Session`
  custom interval types exist with an AUTO workflow on the line;
- for every distinct `processMetrics[].metricGroupId`, upserts a
  recommendation metric (`<metric name>-rec`) on the line, a
  recommendation metric group and the mapping between them;
- when stage status intervals are enabled for the organization,
  creates or updates the scheduled query behind each stage's
  `stageStatusOQL` (writing `intervalTypeId`, `customIntervalTypeId`,
  `intervalTypeName` and `scheduledQueryId` back into the stage) and
  disables managed stage status queries for the line that no stage
  references any more.

Every `metricGroupId` and `scheduledQueryId` must belong to the line's
organization (404 otherwise). Requires write permission on the line;
creating, updating or disabling stage status scheduled queries also
requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.process_ai_config import ProcessAIConfig
from oden.models.set_process_ai_config_request import SetProcessAiConfigRequest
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
    api_instance = oden.ProcessAIApi(api_client)
    set_process_ai_config_request = {"line":{"id":"9b2f6a5e-3c1d-4f7a-8e2b-1a2b3c4d5e6f"},"revision":7,"config":{"version":2,"description":"Raised the melt temperature thresholds","stages":[{"stageId":"default","stageName":"Default","stageStatusOQL":"","processMetrics":[{"id":"melt-temp","metricGroupId":"1f0e2d3c-4b5a-6978-8a9b-0c1d2e3f4a5b","shouldUseAverage":true,"changeThresholds":{"significant":5,"moderate":2,"differenceFunction":"raw"}}],"recommendation":"","stablePeriods":"","currentConditions":""}],"monitorValues":[],"footerValues":[]}} # SetProcessAiConfigRequest | 

    try:
        # Save and publish a line's Process AI config
        api_response = api_instance.set_process_ai_config(set_process_ai_config_request)
        print("The response of ProcessAIApi->set_process_ai_config:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProcessAIApi->set_process_ai_config: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_process_ai_config_request** | [**SetProcessAiConfigRequest**](SetProcessAiConfigRequest.md)|  | 

### Return type

[**ProcessAIConfig**](ProcessAIConfig.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The saved Process AI config. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

