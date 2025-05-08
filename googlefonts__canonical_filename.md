
# Checking file is named canonically.

### `googlefonts/canonical_filename`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



A font's filename must be composed as "<familyname>-<stylename>.ttf":

- Nunito-Regular.ttf

- Oswald-BoldItalic.ttf


Variable fonts must list the axis tags in alphabetical order in
square brackets and separated by commas:

- Roboto[wdth,wght].ttf

- Familyname-Italic[wght].ttf




## Proposal

* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* googlefonts (in section 'Font File Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
