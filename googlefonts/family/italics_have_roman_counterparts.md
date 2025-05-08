
# Ensure Italic styles have Roman counterparts.

### `googlefonts/family/italics_have_roman_counterparts`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



For each font family on Google Fonts, every Italic style must have
a Roman sibling.

This kind of problem was first observed at [1] where the Bold style was
missing but BoldItalic was included.

[1] https://github.com/google/fonts/pull/1482




## Proposal

* https://github.com/fonttools/fontbakery/issues/1733


## Profiles

* googlefonts (in section 'Family Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
