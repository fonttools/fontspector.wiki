
# Check hhea.caretSlopeRise and hhea.caretSlopeRun

### `opentype/caret_slope`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


Checks whether hhea.caretSlopeRise and hhea.caretSlopeRun
match with post.italicAngle.

For Upright fonts, you can set hhea.caretSlopeRise to 1
and hhea.caretSlopeRun to 0.

For Italic fonts, you can set hhea.caretSlopeRise to head.unitsPerEm
and calculate hhea.caretSlopeRun like this:
round(math.tan(
  math.radians(-1 * font["post"].italicAngle)) * font["head"].unitsPerEm)

This check allows for a 0.1° rounding difference between the Italic angle
as calculated by the caret slope and post.italicAngle



## Proposal

* https://github.com/fonttools/fontbakery/issues/3670


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
