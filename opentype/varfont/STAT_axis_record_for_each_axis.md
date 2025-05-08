
# All fvar axes have a correspondent Axis Record on STAT table?

### `opentype/varfont/STAT_axis_record_for_each_axis`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


According to the OpenType spec, there must be an Axis Record
for every axis defined in the fvar table.

https://docs.microsoft.com/en-us/typography/opentype/spec/stat#axis-records



## Proposal

* https://github.com/fonttools/fontbakery/pull/3017


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
