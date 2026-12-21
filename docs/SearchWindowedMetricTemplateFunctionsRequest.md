# SearchWindowedMetricTemplateFunctionsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Return only the template function with exactly this name. | [optional] 

## Example

```python
from oden.models.search_windowed_metric_template_functions_request import SearchWindowedMetricTemplateFunctionsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchWindowedMetricTemplateFunctionsRequest from a JSON string
search_windowed_metric_template_functions_request_instance = SearchWindowedMetricTemplateFunctionsRequest.from_json(json)
# print the JSON string representation of the object
print(SearchWindowedMetricTemplateFunctionsRequest.to_json())

# convert the object into a dict
search_windowed_metric_template_functions_request_dict = search_windowed_metric_template_functions_request_instance.to_dict()
# create an instance of SearchWindowedMetricTemplateFunctionsRequest from a dict
search_windowed_metric_template_functions_request_from_dict = SearchWindowedMetricTemplateFunctionsRequest.from_dict(search_windowed_metric_template_functions_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


