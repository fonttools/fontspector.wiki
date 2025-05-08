
# Stricter unitsPerEm criteria for Google Fonts.

### `googlefonts/unitsperem`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



Even though the OpenType spec allows unitsPerEm to be any value between 16
and 16384, the Google Fonts project aims at a narrower set of reasonable values.

Values above 4000 would likely result in unreasonable filesize increases.




## Proposal

* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* googlefonts (in section 'Font File Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
