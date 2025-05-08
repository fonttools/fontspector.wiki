
# Put an empty glyph on GID 1 right after the .notdef glyph for COLRv0 fonts.

### `empty_glyph_on_gid1_for_colrv0`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


A rendering bug in Windows 10 paints whichever glyph is on GID 1 on top of
some glyphs, colored or not. This only occurs for COLR version 0 fonts.

Having a glyph with no contours on GID 1 is a practical workaround for that.

See https://github.com/googlefonts/gftools/issues/609



## Proposals

* https://github.com/googlefonts/gftools/issues/609
* https://github.com/fonttools/fontbakery/pull/3905


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
