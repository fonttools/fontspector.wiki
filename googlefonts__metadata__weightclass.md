
# Check METADATA.pb font weights are correct.

### `googlefonts/metadata/weightclass`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



Check METADATA.pb font weights are correct.

For static fonts, the metadata weight should be the same as the static font's
OS/2 usWeightClass.

For variable fonts, the weight value should be 400 if the font's wght axis range
includes 400, otherwise it should be the value closest to 400.




## Proposal

* https://github.com/fonttools/fontbakery/issues/2683 and https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* googlefonts (in section 'Metadata Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
