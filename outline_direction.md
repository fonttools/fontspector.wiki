
# Check the direction of the outermost contour in each glyph

### `outline_direction`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



In TrueType fonts, the outermost contour of a glyph should be oriented
clockwise, while the inner contours should be oriented counter-clockwise.
Getting the path direction wrong can lead to rendering issues in some
software.




## Proposal

* https://github.com/fonttools/fontbakery/issues/2056


## Profiles

* googlefonts (in section 'Outline Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
