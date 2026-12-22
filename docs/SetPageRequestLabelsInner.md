# SetPageRequestLabelsInner

One group of labels. Omit `key` for plain tags that belong to no group.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** |  | [optional] 
**values** | **List[str]** |  | 

## Example

```python
from oden.models.set_page_request_labels_inner import SetPageRequestLabelsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SetPageRequestLabelsInner from a JSON string
set_page_request_labels_inner_instance = SetPageRequestLabelsInner.from_json(json)
# print the JSON string representation of the object
print(SetPageRequestLabelsInner.to_json())

# convert the object into a dict
set_page_request_labels_inner_dict = set_page_request_labels_inner_instance.to_dict()
# create an instance of SetPageRequestLabelsInner from a dict
set_page_request_labels_inner_from_dict = SetPageRequestLabelsInner.from_dict(set_page_request_labels_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


