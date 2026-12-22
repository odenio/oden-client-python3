# SetLineAttributesRequest

Attribute values to set on one line.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**line** | [**Line**](Line.md) |  | 
**attributes** | [**List[LineAttribute]**](LineAttribute.md) |  | 
**mode** | **str** | How values already on the line are treated: - &#x60;replace_types&#x60;: replace the line&#39;s values of each mentioned type; keep other types - &#x60;replace_all&#x60;: the sent list becomes the line&#39;s complete set - &#x60;add&#x60;: add the values; remove nothing  | [optional] [default to LineAttributesSetModeReplaceTypes]

## Example

```python
from oden.models.set_line_attributes_request import SetLineAttributesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetLineAttributesRequest from a JSON string
set_line_attributes_request_instance = SetLineAttributesRequest.from_json(json)
# print the JSON string representation of the object
print(SetLineAttributesRequest.to_json())

# convert the object into a dict
set_line_attributes_request_dict = set_line_attributes_request_instance.to_dict()
# create an instance of SetLineAttributesRequest from a dict
set_line_attributes_request_from_dict = SetLineAttributesRequest.from_dict(set_line_attributes_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


