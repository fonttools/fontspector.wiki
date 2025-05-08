
# Ensure that the font can be rasterized by FreeType.

### `freetype_rasterizer`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale

Malformed fonts can cause FreeType to crash.


## Proposal

* https://github.com/fonttools/fontbakery/issues/3642


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
