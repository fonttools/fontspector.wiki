
# Validate foundry-defined design-variation axis tag names.

### `opentype/varfont/foundry_defined_tag_name`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale

According to the OpenType spec's syntactic requirements for
    foundry-defined design-variation axis tags available at
    https://learn.microsoft.com/en-us/typography/opentype/spec/dvaraxisreg

Foundry-defined tags must begin with an uppercase letter
and must use only uppercase letters or digits.


## Proposal

* https://github.com/fonttools/fontbakery/issues/4043


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
