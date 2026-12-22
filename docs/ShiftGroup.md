# ShiftGroup

A shift group: a factory's set of shifts for the ISO weekdays in `days`, applied to the lines in `lines`. As a `set_shift_group` body, `id` selects the group to update; without `id` the group is found by `name` in `factory`, or created (`name` and `days` required). Omitted fields are kept. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**factory** | [**Factory**](Factory.md) |  | [optional] 
**days** | **List[int]** | ISO weekdays, 1 &#x3D; Monday through 7 &#x3D; Sunday. At least one. | [optional] 
**lines** | [**List[Line]**](Line.md) | Lines of the group&#39;s factory the group applies to, each by &#x60;id&#x60; or &#x60;name&#x60;. On set, replaces the group&#39;s current lines.  | [optional] 
**primary** | **bool** | Whether this is the primary shift group of its lines. Defaults to false on create. | [optional] 
**timezone** | **str** | The factory&#39;s timezone, in which shift times are expressed. | [optional] [readonly] 
**shifts** | [**List[Shift]**](Shift.md) | The group&#39;s shifts, ordered by id. On set, the complete list; existing shifts not listed are deleted.  | [optional] 

## Example

```python
from oden.models.shift_group import ShiftGroup

# TODO update the JSON string below
json = "{}"
# create an instance of ShiftGroup from a JSON string
shift_group_instance = ShiftGroup.from_json(json)
# print the JSON string representation of the object
print(ShiftGroup.to_json())

# convert the object into a dict
shift_group_dict = shift_group_instance.to_dict()
# create an instance of ShiftGroup from a dict
shift_group_from_dict = ShiftGroup.from_dict(shift_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


