
# Validates subfamilyNameID and postScriptNameID for the default instance record

### `opentype/varfont/valid_default_instance_nameids`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


According to the 'fvar' documentation in OpenType spec v1.9.1
https://docs.microsoft.com/en-us/typography/opentype/spec/fvar

The default instance of a font is that instance for which the coordinate
value of each axis is the defaultValue specified in the corresponding
variation axis record. An instance record is not required for the default
instance, though an instance record can be provided. When enumerating named
instances, the default instance should be enumerated even if there is no
corresponding instance record. If an instance record is included for the
default instance (that is, an instance record has coordinates set to default
values), then the nameID value should be set to either 2 or 17 or to a
name ID with the same value as name ID 2 or 17. Also, if a postScriptNameID is
included in instance records, and the postScriptNameID value should be set
to 6 or to a name ID with the same value as name ID 6.



## Proposal

* https://github.com/fonttools/fontbakery/issues/3708


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
