
# Validates that all of the instance records in a given font have the same size

### `opentype/varfont/same_size_instance_records`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale

According to the 'fvar' documentation in OpenType spec v1.9
        https://docs.microsoft.com/en-us/typography/opentype/spec/fvar

All of the instance records in a given font must be the same size, with
all either including or omitting the postScriptNameID field. [...]
If the value is 0xFFFF, then the value is ignored, and no PostScript name
equivalent is provided for the instance.


## Proposal

* https://github.com/fonttools/fontbakery/issues/3705


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
