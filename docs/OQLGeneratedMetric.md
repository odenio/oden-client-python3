# OQLGeneratedMetric

An OQL-generated metric and its configuration. As a `set` body: omit `id` to create, include it to update (omitted fields are preserved). 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] 
**name** | **str** | The published metric name, &#x60;display_name&#x60; in snake_case. | [optional] [readonly] 
**display_name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**label** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**line** | [**Line**](Line.md) | The line of &#x60;machine_id&#x60;, where the metric is published. | [optional] [readonly] 
**machine_id** | **UUID** |  | [optional] 
**macro_id** | **UUID** |  | [optional] 
**variables** | **Dict[str, str]** |  | [optional] 
**column_config** | **Dict[str, str]** |  | [optional] 
**schedule** | **str** |  | [optional] 
**use_deltasum** | **bool** |  | [optional] 
**display_decimals** | **int** |  | [optional] 
**unit_id** | **int** |  | [optional] 

## Example

```python
from oden.models.oql_generated_metric import OQLGeneratedMetric

# TODO update the JSON string below
json = "{}"
# create an instance of OQLGeneratedMetric from a JSON string
oql_generated_metric_instance = OQLGeneratedMetric.from_json(json)
# print the JSON string representation of the object
print(OQLGeneratedMetric.to_json())

# convert the object into a dict
oql_generated_metric_dict = oql_generated_metric_instance.to_dict()
# create an instance of OQLGeneratedMetric from a dict
oql_generated_metric_from_dict = OQLGeneratedMetric.from_dict(oql_generated_metric_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


