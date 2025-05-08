
# Name table ID 6 (PostScript name) must be consistent across platforms.

### `opentype/name/postscript_name_consistency`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


The PostScript name entries in the font's 'name' table should be
consistent across platforms.

This is the TTF/CFF2 equivalent of the CFF 'name/postscript_vs_cff' check.



## Proposal

* https://github.com/fonttools/fontbakery/pull/2394


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
