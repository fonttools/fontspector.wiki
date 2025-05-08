
# Check glyphs do not have duplicate components which have the same x,y coordinates.

### `opentype/glyf_non_transformed_duplicate_components`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


There have been cases in which fonts had faulty double quote marks, with each
of them containing two single quote marks as components with the same
x, y coordinates which makes them visually look like single quote marks.

This check ensures that glyphs do not contain duplicate components
which have the same x,y coordinates.



## Proposal

* https://github.com/fonttools/fontbakery/pull/2709


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
