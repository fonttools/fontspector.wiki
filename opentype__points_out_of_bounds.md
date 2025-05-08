
# Check for points out of bounds

### `opentype/points_out_of_bounds`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


The glyf table specifies a bounding box for each glyph. This check
ensures that all points in all glyph paths are within the bounding
box. Glyphs with out-of-bounds points can cause rendering issues in
some software, and should be corrected.



## Proposal

* https://github.com/fonttools/fontbakery/issues/735


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
