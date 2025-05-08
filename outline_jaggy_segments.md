
# Do outlines contain any jaggy segments?

### `outline_jaggy_segments`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



This check heuristically detects outline segments which form a particularly
small angle, indicative of an outline error. This may cause false positives
in cases such as extreme ink traps, so should be regarded as advisory and
backed up by manual inspection.




## Proposal

* https://github.com/fonttools/fontbakery/issues/3064


## Profiles

* googlefonts (in section 'Outline Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
