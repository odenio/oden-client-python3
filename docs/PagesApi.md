# oden.PagesApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_page**](PagesApi.md#delete_page) | **POST** /v2/page/delete | Delete a page
[**delete_page_component_template**](PagesApi.md#delete_page_component_template) | **POST** /v2/page_component_template/delete | Delete a page component template
[**get_page**](PagesApi.md#get_page) | **POST** /v2/page/get | Get a page&#39;s full configuration
[**publish_page**](PagesApi.md#publish_page) | **POST** /v2/page/publish | Publish a page revision
[**restore_page_revision**](PagesApi.md#restore_page_revision) | **POST** /v2/page_revision/restore | Restore an earlier page revision
[**search_page_component_templates**](PagesApi.md#search_page_component_templates) | **POST** /v2/page_component_template/search | Search page component templates
[**search_page_revisions**](PagesApi.md#search_page_revisions) | **POST** /v2/page_revision/search | List a page&#39;s revisions
[**search_page_templates**](PagesApi.md#search_page_templates) | **POST** /v2/page_template/search | Search page templates
[**search_pages**](PagesApi.md#search_pages) | **POST** /v2/page/search | Search Page Builder pages
[**set_page**](PagesApi.md#set_page) | **POST** /v2/page/set | Create a page, or save a new revision of one
[**set_page_component_template**](PagesApi.md#set_page_component_template) | **POST** /v2/page_component_template/set | Create or update a page component template


# **delete_page**
> SearchUnmappedTagsRequestDevicesInner delete_page(search_unmapped_tags_request_devices_inner)

Delete a page

Deletes a page and its components. The history is kept but the page no
longer appears in searches and cannot be read or restored through the
API. Deleting a page that does not exist (or was already deleted) is a
404.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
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
    api_instance = oden.PagesApi(api_client)
    search_unmapped_tags_request_devices_inner = {"id":"3f0c0a52-7d4e-4b8e-9a51-2a8f1b2c3d4e"} # SearchUnmappedTagsRequestDevicesInner | 

    try:
        # Delete a page
        api_response = api_instance.delete_page(search_unmapped_tags_request_devices_inner)
        print("The response of PagesApi->delete_page:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PagesApi->delete_page: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_unmapped_tags_request_devices_inner** | [**SearchUnmappedTagsRequestDevicesInner**](SearchUnmappedTagsRequestDevicesInner.md)|  | 

### Return type

[**SearchUnmappedTagsRequestDevicesInner**](SearchUnmappedTagsRequestDevicesInner.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The page was deleted. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_page_component_template**
> SearchUnmappedTagsRequestDevicesInner delete_page_component_template(search_unmapped_tags_request_devices_inner)

Delete a page component template

Deletes one of your organization's component templates. Pages that
copied its components keep them; a `templateLink` to it no longer
resolves. Global templates can only be deleted by Oden admins.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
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
    api_instance = oden.PagesApi(api_client)
    search_unmapped_tags_request_devices_inner = {"id":"0b9c8d7e-6f5a-4b3c-2d1e-0f9a8b7c6d5e"} # SearchUnmappedTagsRequestDevicesInner | 

    try:
        # Delete a page component template
        api_response = api_instance.delete_page_component_template(search_unmapped_tags_request_devices_inner)
        print("The response of PagesApi->delete_page_component_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PagesApi->delete_page_component_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_unmapped_tags_request_devices_inner** | [**SearchUnmappedTagsRequestDevicesInner**](SearchUnmappedTagsRequestDevicesInner.md)|  | 

### Return type

[**SearchUnmappedTagsRequestDevicesInner**](SearchUnmappedTagsRequestDevicesInner.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The template was deleted. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_page**
> Page get_page(get_page_request)

Get a page's full configuration

Returns one page with its component tree, variables and config.
Identify the page by `id` or by `url_slug`.

Which revision is returned:
- default: the active (published) revision, which is what users see.
- `draft: true`: the most recently written revision. This is an
  unpublished draft when one has been saved since the last publish,
  otherwise it is the active revision. Check `status`.
- `revision: N`: that revision from the page's history (see
  `search_page_revisions`).

`revision` and `draft` cannot be combined.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.get_page_request import GetPageRequest
from oden.models.page import Page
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
    api_instance = oden.PagesApi(api_client)
    get_page_request = {"url_slug":"extruder-overview"} # GetPageRequest | 

    try:
        # Get a page's full configuration
        api_response = api_instance.get_page(get_page_request)
        print("The response of PagesApi->get_page:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PagesApi->get_page: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **get_page_request** | [**GetPageRequest**](GetPageRequest.md)|  | 

### Return type

[**Page**](Page.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The page. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **publish_page**
> Page publish_page(publish_page_request)

Publish a page revision

Makes a revision the active one users see. Omit `revision` to publish
the latest revision (normally the draft saved with
`set_page` `as_draft: true`). Publishing the revision that is already
active is a no-op that returns the page.

To bring back an older, superseded revision use
`restore_page_revision` instead, which copies it into a new revision.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.page import Page
from oden.models.publish_page_request import PublishPageRequest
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
    api_instance = oden.PagesApi(api_client)
    publish_page_request = {"id":"3f0c0a52-7d4e-4b8e-9a51-2a8f1b2c3d4e"} # PublishPageRequest | 

    try:
        # Publish a page revision
        api_response = api_instance.publish_page(publish_page_request)
        print("The response of PagesApi->publish_page:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PagesApi->publish_page: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **publish_page_request** | [**PublishPageRequest**](PublishPageRequest.md)|  | 

### Return type

[**Page**](Page.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The active revision after publishing. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **restore_page_revision**
> Page restore_page_revision(restore_page_revision_request)

Restore an earlier page revision

Copies revision `revision` (metadata and component tree) into a new
revision of the page. History is kept: the restored content gets the
next revision number. Published immediately unless `as_draft: true`.
The same dataset and template checks as `set_page` apply.

`expected_revision` works as in `set_page`.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.page import Page
from oden.models.restore_page_revision_request import RestorePageRevisionRequest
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
    api_instance = oden.PagesApi(api_client)
    restore_page_revision_request = {"id":"3f0c0a52-7d4e-4b8e-9a51-2a8f1b2c3d4e","revision":2,"as_draft":true} # RestorePageRevisionRequest | 

    try:
        # Restore an earlier page revision
        api_response = api_instance.restore_page_revision(restore_page_revision_request)
        print("The response of PagesApi->restore_page_revision:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PagesApi->restore_page_revision: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **restore_page_revision_request** | [**RestorePageRevisionRequest**](RestorePageRevisionRequest.md)|  | 

### Return type

[**Page**](Page.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The new revision holding the restored content. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_page_component_templates**
> List[PageComponentTemplate] search_page_component_templates(set_calculated_metric_request_machine)

Search page component templates

Lists the reusable component subtrees available to your organization:
its own and Oden's global ones (`global: true`). Filter by `id` or by
`name` (case-insensitive substring).

A template's `config` is normally
`{"root_id": "...", "components": [{"id", "parent_id", "type", "parameters"}]}`.
To use one, copy its components into a page with `set_page` (new ids
are fine) and optionally set `templateLink: {"templateId": "<id>"}` in
the root component's `parameters`.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.page_component_template import PageComponentTemplate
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
    api_instance = oden.PagesApi(api_client)
    set_calculated_metric_request_machine = {"name":"kpi"} # SetCalculatedMetricRequestMachine | 

    try:
        # Search page component templates
        api_response = api_instance.search_page_component_templates(set_calculated_metric_request_machine)
        print("The response of PagesApi->search_page_component_templates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PagesApi->search_page_component_templates: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_calculated_metric_request_machine** | [**SetCalculatedMetricRequestMachine**](SetCalculatedMetricRequestMachine.md)|  | 

### Return type

[**List[PageComponentTemplate]**](PageComponentTemplate.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching component templates. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_page_revisions**
> List[PageRevision] search_page_revisions(search_page_revisions_request)

List a page's revisions

Lists a page's revisions, newest first, without their components. Use
`get_page` with `revision` to read one in full.

`status` is `active` for the published revision, `draft` for a
revision saved as a draft and never published, and `inactive` for a
revision that was active earlier and has been superseded.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.page_revision import PageRevision
from oden.models.search_page_revisions_request import SearchPageRevisionsRequest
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
    api_instance = oden.PagesApi(api_client)
    search_page_revisions_request = {"id":"3f0c0a52-7d4e-4b8e-9a51-2a8f1b2c3d4e","limit":10} # SearchPageRevisionsRequest | 

    try:
        # List a page's revisions
        api_response = api_instance.search_page_revisions(search_page_revisions_request)
        print("The response of PagesApi->search_page_revisions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PagesApi->search_page_revisions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_page_revisions_request** | [**SearchPageRevisionsRequest**](SearchPageRevisionsRequest.md)|  | 

### Return type

[**List[PageRevision]**](PageRevision.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The revisions, newest first. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_page_templates**
> List[PageTemplate] search_page_templates(set_calculated_metric_request_machine)

Search page templates

Lists the whole-page templates available to your organization: its own
and Oden's global ones (`global: true`). Filter by `id` or by `name`
(case-insensitive substring). Read-only.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.page_template import PageTemplate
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
    api_instance = oden.PagesApi(api_client)
    set_calculated_metric_request_machine = {} # SetCalculatedMetricRequestMachine | 

    try:
        # Search page templates
        api_response = api_instance.search_page_templates(set_calculated_metric_request_machine)
        print("The response of PagesApi->search_page_templates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PagesApi->search_page_templates: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_calculated_metric_request_machine** | [**SetCalculatedMetricRequestMachine**](SetCalculatedMetricRequestMachine.md)|  | 

### Return type

[**List[PageTemplate]**](PageTemplate.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching templates. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_pages**
> List[Page] search_pages(search_pages_request)

Search Page Builder pages

Lists your organization's Page Builder pages (the successor to
dashboards). Returns metadata only; use `get_page` for a page's
components, variables and config.

Every filter is optional and they combine with AND: `id` and `url_slug`
match exactly, `name` is a case-insensitive substring match, `label`
matches any label value. Results are sorted by name.

Any user of the organization can read its pages.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.page import Page
from oden.models.search_pages_request import SearchPagesRequest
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
    api_instance = oden.PagesApi(api_client)
    search_pages_request = {} # SearchPagesRequest | 

    try:
        # Search Page Builder pages
        api_response = api_instance.search_pages(search_pages_request)
        print("The response of PagesApi->search_pages:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PagesApi->search_pages: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_pages_request** | [**SearchPagesRequest**](SearchPagesRequest.md)|  | 

### Return type

[**List[Page]**](Page.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The matching pages. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_page**
> Page set_page(set_page_request)

Create a page, or save a new revision of one

**Create** (no `id`): `name` and `url_slug` are required. The page is
created in your organization and published immediately; `as_draft` and
`expected_revision` are not accepted on create.

**Update** (with `id`): writes a new revision. Fields you omit keep
their current value. With `as_draft: true` the revision is saved as a
draft that users do not see until `publish_page`; drafts are based on
the latest revision. Without it the revision is published immediately
and is based on the active revision (an unpublished draft is left in
history, not merged).

`components`, when sent, is the **whole** component tree and replaces
the previous one; omit it to keep the current tree. To change one
component, read the page with `get_page`, edit the tree, and send it
back. An empty list is rejected.

Component ids: keep the `id` of components already on the page. For
new components use a placeholder such as `"new:tile-1"` and refer to it
from `parent_id` or from inside other components' `parameters` (e.g.
`childOrder`, layout entries); the server replaces it with a new UUID
everywhere it appears as a whole string or object key, so pick a
placeholder that is not otherwise used in `parameters`. Any id that
is not already on this page is treated as a placeholder. The response
carries the final ids. Every `parent_id` must name another component
in the request.

Datasets: every `datasetId` inside component `parameters` must be the
id of an OQL macro of the page's organization or a global macro, and
every `templateLink.templateId` must be a component template of the
page's organization or a global one.

`expected_revision` enables optimistic concurrency: the write is
refused with 409 when the page's latest revision is not that number.
The check runs just before the write and is not atomic with it.

Requires an organization admin token.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.page import Page
from oden.models.set_page_request import SetPageRequest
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
    api_instance = oden.PagesApi(api_client)
    set_page_request = {"name":"Extruder Overview","url_slug":"extruder-overview","components":[{"id":"new:grid","type":"grid","parameters":{"cols":12,"rowHeight":20,"margin":[6,6]}},{"id":"new:tile","parent_id":"new:grid","type":"gridTile","parameters":{"layout":{"lg":{"x":0,"y":0,"w":3,"h":6}}}},{"id":"new:speed","parent_id":"new:tile","type":"value","parameters":{"dataset":{"datasetId":"6a1d0f8e-2b1c-4d3e-8f7a-9b0c1d2e3f40"}}}]} # SetPageRequest | 

    try:
        # Create a page, or save a new revision of one
        api_response = api_instance.set_page(set_page_request)
        print("The response of PagesApi->set_page:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PagesApi->set_page: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_page_request** | [**SetPageRequest**](SetPageRequest.md)|  | 

### Return type

[**Page**](Page.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The revision that was written. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**409** | The entity already exists in a shape that conflicts with the request, or a concurrent request created it and the conflict did not resolve on retry. The message says which.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_page_component_template**
> PageComponentTemplate set_page_component_template(page_component_template)

Create or update a page component template

**Create** (no `id`): `name` and `config` are required. The template
belongs to your organization, or is global when `global: true`.

**Update** (with `id`): fields you omit keep their current value. A
template cannot move between your organization and global.

Every `datasetId` inside `config` must be an OQL macro of the
template's organization or a global macro (global templates may only
reference global macros).

Requires an organization admin token; global templates can only be
written by Oden admins.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.page_component_template import PageComponentTemplate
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
    api_instance = oden.PagesApi(api_client)
    page_component_template = {"name":"KPI tile","description":"Value tile bound to a line's OEE dataset","config":{"root_id":"tile","components":[{"id":"tile","parent_id":null,"type":"gridTile","parameters":{}},{"id":"oee","parent_id":"tile","type":"value","parameters":{"dataset":{"datasetId":"6a1d0f8e-2b1c-4d3e-8f7a-9b0c1d2e3f40"}}}]}} # PageComponentTemplate | 

    try:
        # Create or update a page component template
        api_response = api_instance.set_page_component_template(page_component_template)
        print("The response of PagesApi->set_page_component_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PagesApi->set_page_component_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page_component_template** | [**PageComponentTemplate**](PageComponentTemplate.md)|  | 

### Return type

[**PageComponentTemplate**](PageComponentTemplate.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The template after the write. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**403** | User has provided valid credentials but is not authorized to access the entity  |  -  |
**404** | Entity not found |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

