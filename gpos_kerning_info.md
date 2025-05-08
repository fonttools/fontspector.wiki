
# Does GPOS table have kerning information?

### `gpos_kerning_info`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


Well-designed fonts use kerning to improve the spacing between
specific pairs of glyphs. This check ensures that the font has
kerning information in the GPOS table. It can be ignored if the
design or writing system does not require kerning.



## Proposal

* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
