
# Does the number of glyphs in the loca table match the maxp table?

### `opentype/loca/maxp_num_glyphs`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


The 'maxp' table contains various statistics about the font, including the
number of glyphs in the font. The 'loca' table contains the offsets to the
locations of the glyphs in the font. The number of offsets in the 'loca' table
should match the number of glyphs in the 'maxp' table. A failure here indicates
a problem with the font compiler.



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
