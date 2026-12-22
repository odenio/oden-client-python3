# PageRevision

One revision of a page, without its components.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**revision** | **int** |  | [optional] 
**status** | [**PageRevisionStatus**](PageRevisionStatus.md) |  | [optional] 
**name** | **str** |  | [optional] 
**updated_at** | **datetime** | When this revision was written. | [optional] 
**updated_by** | **str** |  | [optional] 
**component_count** | **int** |  | [optional] 

## Example

```python
from oden.models.page_revision import PageRevision

# TODO update the JSON string below
json = "{}"
# create an instance of PageRevision from a JSON string
page_revision_instance = PageRevision.from_json(json)
# print the JSON string representation of the object
print(PageRevision.to_json())

# convert the object into a dict
page_revision_dict = page_revision_instance.to_dict()
# create an instance of PageRevision from a dict
page_revision_from_dict = PageRevision.from_dict(page_revision_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


