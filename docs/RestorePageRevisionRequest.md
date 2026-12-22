# RestorePageRevisionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**revision** | **int** | The revision whose content to restore. | 
**as_draft** | **bool** | Save the restored content as an unpublished draft. | [optional] [default to False]
**expected_revision** | **int** | Refuse the write with 409 unless the page&#39;s latest revision is this number. | [optional] 

## Example

```python
from oden.models.restore_page_revision_request import RestorePageRevisionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RestorePageRevisionRequest from a JSON string
restore_page_revision_request_instance = RestorePageRevisionRequest.from_json(json)
# print the JSON string representation of the object
print(RestorePageRevisionRequest.to_json())

# convert the object into a dict
restore_page_revision_request_dict = restore_page_revision_request_instance.to_dict()
# create an instance of RestorePageRevisionRequest from a dict
restore_page_revision_request_from_dict = RestorePageRevisionRequest.from_dict(restore_page_revision_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


