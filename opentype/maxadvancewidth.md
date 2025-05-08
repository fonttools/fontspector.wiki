
# MaxAdvanceWidth is consistent with values in the Hmtx and Hhea tables?

### `opentype/maxadvancewidth`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


The 'hhea' table contains a field which specifies the maximum advance width.
This value should be consistent with the maximum advance width of all glyphs
specified in the 'hmtx' table.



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
