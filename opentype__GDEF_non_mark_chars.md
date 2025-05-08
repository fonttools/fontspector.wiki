
# Check GDEF mark glyph class doesn't have characters that are not marks.

### `opentype/GDEF_non_mark_chars`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


Glyphs in the GDEF mark glyph class become non-spacing and may be repositioned
if they have mark anchors.

Only combining mark glyphs should be in that class. Any non-mark glyph
must not be in that class, in particular spacing glyphs.



## Proposal

* https://github.com/fonttools/fontbakery/issues/2877


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
