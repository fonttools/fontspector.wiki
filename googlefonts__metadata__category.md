
# Ensure METADATA.pb category field is valid.

### `googlefonts/metadata/category`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



There are only five acceptable values for the category field in a METADATA.pb
file:

- MONOSPACE

- SANS_SERIF

- SERIF

- DISPLAY

- HANDWRITING

This check is meant to avoid typos in this field.




## Proposal

* https://github.com/fonttools/fontbakery/issues/2972


## Profiles

* googlefonts (in section 'Metadata Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
