
# Validates that all of the instance records in a given font have distinct data

### `opentype/varfont/distinct_instance_records`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale

According to the 'fvar' documentation in OpenType spec v1.9
        https://docs.microsoft.com/en-us/typography/opentype/spec/fvar

All of the instance records in a font should have distinct coordinates
and distinct subfamilyNameID and postScriptName ID values. If two or more
records share the same coordinates, the same nameID values or the same
postScriptNameID values, then all but the first can be ignored.


## Proposal

* https://github.com/fonttools/fontbakery/issues/3706


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
