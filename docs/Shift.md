# Shift

A shift, a named block of time inside a shift group. In a `set_shift_group` request an entry matches an existing shift of the group by `id`, else by `name`, and a match keeps the fields you omit. A new shift needs `name`, `start_hour` and `length_minutes`. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**start_hour** | **int** | Hour of day the shift starts, in the factory&#39;s timezone. | [optional] 
**start_minute** | **int** | Minute of the hour the shift starts. Defaults to 0 for a new shift. | [optional] 
**length_minutes** | **int** | Duration of the shift in minutes. | [optional] 
**first_shift** | **bool** | Whether this is the first shift of the day. At most one per group; defaults to false for a new shift. | [optional] 

## Example

```python
from oden.models.shift import Shift

# TODO update the JSON string below
json = "{}"
# create an instance of Shift from a JSON string
shift_instance = Shift.from_json(json)
# print the JSON string representation of the object
print(Shift.to_json())

# convert the object into a dict
shift_dict = shift_instance.to_dict()
# create an instance of Shift from a dict
shift_from_dict = Shift.from_dict(shift_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


