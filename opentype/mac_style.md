
# Checking head.macStyle value.

### `opentype/mac_style`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


The values of the flags on the macStyle entry on the 'head' OpenType table
that describe whether a font is bold and/or italic must be coherent with the
actual style of the font as inferred by its filename.



## Proposal

* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
