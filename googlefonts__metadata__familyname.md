
# Check that METADATA.pb family values are all the same.

### `googlefonts/metadata/familyname`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



The METADATA.pb file includes a family name field for each font
file in the family. The value of this field should be the same
for all fonts in the family.




## Proposal

* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* googlefonts (in section 'Metadata Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
