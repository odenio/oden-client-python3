# oden.ActionSchemasApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_action_schema**](ActionSchemasApi.md#delete_action_schema) | **POST** /v2/action_schema/delete | Delete an action schema
[**restore_action_schema_revision**](ActionSchemasApi.md#restore_action_schema_revision) | **POST** /v2/action_schema_revision/restore | Restore an action schema to an earlier revision
[**search_action_schema_revisions**](ActionSchemasApi.md#search_action_schema_revisions) | **POST** /v2/action_schema_revision/search | List an action schema&#39;s revisions
[**search_action_schemas**](ActionSchemasApi.md#search_action_schemas) | **POST** /v2/action_schema/search | Search action schemas
[**set_action_schema**](ActionSchemasApi.md#set_action_schema) | **POST** /v2/action_schema/set | Create or update an action schema


# **delete_action_schema**
> ActionSchema delete_action_schema(search_unmapped_tags_request_devices_inner)

Delete an action schema

Deletes an action schema by `id` (required) and returns it as it was before
deletion. Page Builder buttons that reference it stop working; nothing
checks for them first. The revision history is kept and
`search_action_schema_revisions` still lists it. Deleting an already
deleted schema, or another organization's schema, is a 404.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.action_schema import ActionSchema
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
    api_instance = oden.ActionSchemasApi(api_client)
    search_unmapped_tags_request_devices_inner = {"id":"3b0a7f52-2c1d-4e8f-9a61-0c5d2e7b9f14"} # SearchUnmappedTagsRequestDevicesInner | 

    try:
        # Delete an action schema
        api_response = api_instance.delete_action_schema(search_unmapped_tags_request_devices_inner)
        print("The response of ActionSchemasApi->delete_action_schema:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ActionSchemasApi->delete_action_schema: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_unmapped_tags_request_devices_inner** | [**SearchUnmappedTagsRequestDevicesInner**](SearchUnmappedTagsRequestDevicesInner.md)|  | 

### Return type

[**ActionSchema**](ActionSchema.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The action schema as it was before deletion. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **restore_action_schema_revision**
> ActionSchema restore_action_schema_revision(restore_action_schema_revision_request)

Restore an action schema to an earlier revision

Writes the `name`, `inputs`, `form_schema`, `ui_schema` and
`write_template` of revision `revision` of schema `id` as a new revision,
and returns the schema after the restore. Earlier revisions are untouched,
so a restore can itself be undone. Both `id` and `revision` are required.

A deleted schema cannot be restored (400); create a new one with
`set_action_schema` from the revision's content instead. If the restored
`name` is now used by another schema of your organization, the restore is
a 409.

Requires an organization admin token. Another organization's schema, or a
revision that does not exist, is a 404.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.action_schema import ActionSchema
from oden.models.restore_action_schema_revision_request import RestoreActionSchemaRevisionRequest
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
    api_instance = oden.ActionSchemasApi(api_client)
    restore_action_schema_revision_request = {"id":"3b0a7f52-2c1d-4e8f-9a61-0c5d2e7b9f14","revision":2} # RestoreActionSchemaRevisionRequest | 

    try:
        # Restore an action schema to an earlier revision
        api_response = api_instance.restore_action_schema_revision(restore_action_schema_revision_request)
        print("The response of ActionSchemasApi->restore_action_schema_revision:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ActionSchemasApi->restore_action_schema_revision: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **restore_action_schema_revision_request** | [**RestoreActionSchemaRevisionRequest**](RestoreActionSchemaRevisionRequest.md)|  | 

### Return type

[**ActionSchema**](ActionSchema.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The action schema after the restore. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_action_schema_revisions**
> List[ActionSchemaRevision] search_action_schema_revisions(search_oql_macro_revisions_request)

List an action schema's revisions

Returns the revision history of one action schema (`id` required), newest
first, including deleted schemas. Each revision carries the schema's full
content at that point, when it was in effect (`valid_from`/`valid_to`;
`valid_to` is absent on the current revision) and who wrote it. When the
newest revision has a `valid_to`, the schema has been deleted. Revisions
are numbered from 0. `limit` caps how many are returned (default 20,
maximum 200).

Use a `revision` number with `restore_action_schema_revision` to roll back.

Any user of the organization may list revisions; another organization's
schema is a 404.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.action_schema_revision import ActionSchemaRevision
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
    api_instance = oden.ActionSchemasApi(api_client)
    search_oql_macro_revisions_request = {"id":"3b0a7f52-2c1d-4e8f-9a61-0c5d2e7b9f14","limit":5} # SearchOqlMacroRevisionsRequest | 

    try:
        # List an action schema's revisions
        api_response = api_instance.search_action_schema_revisions(search_oql_macro_revisions_request)
        print("The response of ActionSchemasApi->search_action_schema_revisions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ActionSchemasApi->search_action_schema_revisions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_oql_macro_revisions_request** | [**SearchOqlMacroRevisionsRequest**](SearchOqlMacroRevisionsRequest.md)|  | 

### Return type

[**List[ActionSchemaRevision]**](ActionSchemaRevision.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The schema&#39;s revisions, newest first. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_action_schemas**
> List[ActionSchema] search_action_schemas(set_calculated_metric_request_machine)

Search action schemas

Lists your organization's action schemas. Filter by exact `id` or exact
`name`; omit both to list every schema. Filters combine with AND. No match
returns an empty list. Results are sorted by name.

An action schema defines the form an operator fills in from a Page Builder
`button` component (which references it as `actionSchemaId`) and what the
submission writes:
- `inputs`: runtime context the schema needs, an object mapping a key to
  `{"type": "string" | "number" | "options", "required": <bool>}`.
- `form_schema`: a JSON Schema (draft-07) for the form fields. A field can
  take its choices from an input with `"x-options": "{{inputs.<key>}}"`.
- `ui_schema`: a react-jsonschema-form UI schema for those fields.
- `write_template`: what a submission writes, with `{{formData.<field>}}`
  and `{{now}}` expressions. `{}` is "spread mode": all form data is
  written under the schema's `name` with a `Responded At` timestamp.

Any user of the organization may search.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.action_schema import ActionSchema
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
    api_instance = oden.ActionSchemasApi(api_client)
    set_calculated_metric_request_machine = {} # SetCalculatedMetricRequestMachine | 

    try:
        # Search action schemas
        api_response = api_instance.search_action_schemas(set_calculated_metric_request_machine)
        print("The response of ActionSchemasApi->search_action_schemas:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ActionSchemasApi->search_action_schemas: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_calculated_metric_request_machine** | [**SetCalculatedMetricRequestMachine**](SetCalculatedMetricRequestMachine.md)|  | 

### Return type

[**List[ActionSchema]**](ActionSchema.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching action schemas. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_action_schema**
> ActionSchema set_action_schema(set_action_schema_request)

Create or update an action schema

**Create** (no `id`): `name` is required; `inputs`, `form_schema`,
`ui_schema` and `write_template` default to `{}`. The schema is created in
your organization. A name already used by another of your organization's
schemas is a 409; update that schema by `id` instead. Create is not
idempotent: repeating it after a success returns 409.

**Update** (with `id`): fields you omit (or send as `null`) keep their
current value; send `{}` to clear one. Every update writes a new revision
(see `search_action_schema_revisions`). Pass `expected_revision` (the
`revision` from `search_action_schemas`) to fail with a 409 instead of
overwriting a change someone else made since you read it. Another
organization's schema, and a deleted one, is a 404.

`inputs`, `form_schema`, `ui_schema` and `write_template` must each be a
JSON object (a string holding a JSON object is also accepted). Each value
of `inputs` must be `{"type": "string" | "number" | "options",
"required": true | false}`. Template expressions are not checked.
See `search_action_schemas` for what each field means.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.action_schema import ActionSchema
from oden.models.set_action_schema_request import SetActionSchemaRequest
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
    api_instance = oden.ActionSchemasApi(api_client)
    set_action_schema_request = {"name":"Downtime Reason","inputs":{"reasons":{"type":"options","required":true}},"form_schema":{"type":"object","required":["reason"],"properties":{"reason":{"type":"string","title":"Reason","x-options":"{{inputs.reasons}}"},"comment":{"type":"string","title":"Comment"}}},"ui_schema":{"comment":{"ui:widget":"textarea"}},"write_template":{"Reason":"{{formData.reason}}","Comment":"{{formData.comment}}","Submitted At":"{{now}}"}} # SetActionSchemaRequest | 

    try:
        # Create or update an action schema
        api_response = api_instance.set_action_schema(set_action_schema_request)
        print("The response of ActionSchemasApi->set_action_schema:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ActionSchemasApi->set_action_schema: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_action_schema_request** | [**SetActionSchemaRequest**](SetActionSchemaRequest.md)|  | 

### Return type

[**ActionSchema**](ActionSchema.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The action schema after set. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

