# PublishPageRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**revision** | **int** | The revision to publish. Defaults to the latest revision. | [optional] 

## Example

```python
from oden.models.publish_page_request import PublishPageRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PublishPageRequest from a JSON string
publish_page_request_instance = PublishPageRequest.from_json(json)
# print the JSON string representation of the object
print(PublishPageRequest.to_json())

# convert the object into a dict
publish_page_request_dict = publish_page_request_instance.to_dict()
# create an instance of PublishPageRequest from a dict
publish_page_request_from_dict = PublishPageRequest.from_dict(publish_page_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


