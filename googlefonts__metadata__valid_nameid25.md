
# Check name ID 25 to end with "Italic" for Italic VFs.

### `googlefonts/metadata/valid_nameid25`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



Due to a bug in (at least) Adobe Indesign, name ID 25
needs to be different for Italic VFs than their Upright counterparts.
Google Fonts chooses to append "Italic" here.




## Proposal

* https://github.com/fonttools/fontbakery/issues/3024 and https://github.com/googlefonts/gftools/issues/297 and https://typo.social/@arrowtype/110430680157544757


## Profiles

* googlefonts (in section 'Metadata Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
