# WindowedMetricTemplateFunction

A global function a windowed metric's `template_name` can refer to.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**variables** | **List[str]** | The variables the function takes, in order. | [optional] 
**descriptions** | **List[str]** | A description of each variable, in the same order as &#x60;variables&#x60;. | [optional] 

## Example

```python
from oden.models.windowed_metric_template_function import WindowedMetricTemplateFunction

# TODO update the JSON string below
json = "{}"
# create an instance of WindowedMetricTemplateFunction from a JSON string
windowed_metric_template_function_instance = WindowedMetricTemplateFunction.from_json(json)
# print the JSON string representation of the object
print(WindowedMetricTemplateFunction.to_json())

# convert the object into a dict
windowed_metric_template_function_dict = windowed_metric_template_function_instance.to_dict()
# create an instance of WindowedMetricTemplateFunction from a dict
windowed_metric_template_function_from_dict = WindowedMetricTemplateFunction.from_dict(windowed_metric_template_function_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


