# oden.ProductMappingsApi

All URIs are relative to *https://api.oden.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_product_mapping**](ProductMappingsApi.md#delete_product_mapping) | **POST** /v2/product_mapping/delete | Unmap a product from a line
[**search_product_mappings**](ProductMappingsApi.md#search_product_mappings) | **POST** /v2/product_mapping/search | Search product-to-line mappings
[**set_product_mapping**](ProductMappingsApi.md#set_product_mapping) | **POST** /v2/product_mapping/set | Map a product to a line


# **delete_product_mapping**
> ProductMapping delete_product_mapping(product_mapping)

Unmap a product from a line

Remove the mapping between a Product and a Line, so the Line no longer lists the Product as one it
produces. Both `line` and `product` are required, and each may be identified the same way as in their
`search` endpoints (`id`, or `name` - a line by name also needs its `factory`).

- The Product itself is not deleted (use `product/delete` for that), and neither are runs or targets
  recorded for this product on this line.
- Fails with 404 if the line or product does not exist in the caller's organization, or if the product
  is not currently mapped to the line. Deleting an already-removed mapping therefore returns 404.

Requires an organization admin with write access to the line.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.product_mapping import ProductMapping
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
    api_instance = oden.ProductMappingsApi(api_client)
    product_mapping = {"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},"product":{"id":"b5da7b1f-3c16-5084-a5da-95b2eba5a4db"}} # ProductMapping | 

    try:
        # Unmap a product from a line
        api_response = api_instance.delete_product_mapping(product_mapping)
        print("The response of ProductMappingsApi->delete_product_mapping:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductMappingsApi->delete_product_mapping: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **product_mapping** | [**ProductMapping**](ProductMapping.md)|  | 

### Return type

[**ProductMapping**](ProductMapping.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The removed mapping. |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**404** | Entity not found |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_product_mappings**
> List[ProductMapping] search_product_mappings(product_mapping)

Search product-to-line mappings

Searches for Product Mappings.

May be used to confirm a Product Mapping exists.

Much like `product/search`, may be used to get `name`s of line or product from `id`s,
or `id`s from `name`s.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.product_mapping import ProductMapping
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
    api_instance = oden.ProductMappingsApi(api_client)
    product_mapping = {"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},"product":{"id":"b5da7b1f-3c16-5084-a5da-95b2eba5a4db"}} # ProductMapping | 

    try:
        # Search product-to-line mappings
        api_response = api_instance.search_product_mappings(product_mapping)
        print("The response of ProductMappingsApi->search_product_mappings:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductMappingsApi->search_product_mappings: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **product_mapping** | [**ProductMapping**](ProductMapping.md)|  | 

### Return type

[**List[ProductMapping]**](ProductMapping.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of product mappings. |  -  |
**409** | A {match: \&quot;unique\&quot;} was requested, but multiple entities matched the search parameters.  |  -  |
**401** | User has provided either no credentials or invalid credentials |  -  |
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_product_mapping**
> set_product_mapping(product_mapping)

Map a product to a line

Map a Product to a Line - implying this Line can produce, or is producing this Product.

If the supplied Product doesn't exist, it will be created.


### Example

* Api Key Authentication (APIKeyAuth):

```python
import oden
from oden.models.product_mapping import ProductMapping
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
    api_instance = oden.ProductMappingsApi(api_client)
    product_mapping = {"line":{"id":"2fc8b5e5-fb88-48a7-9c35-4a763206608c"},"product":{"id":"b5da7b1f-3c16-5084-a5da-95b2eba5a4db"}} # ProductMapping | 

    try:
        # Map a product to a line
        api_instance.set_product_mapping(product_mapping)
    except Exception as e:
        print("Exception when calling ProductMappingsApi->set_product_mapping: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **product_mapping** | [**ProductMapping**](ProductMapping.md)|  | 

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
**500** | An internal server error has occurred. If reporting the error to Oden, include the ID returned in this response to aid in debugging.  |  -  |
**400** | The request is malformed. Either one of the input parameters is invalid (ParameterError body), or this endpoint does not support the combination of inputs supplied (GenericError body, error message prefixed \&quot;Unimplemented:\&quot;).  |  -  |
**404** | Entity not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

