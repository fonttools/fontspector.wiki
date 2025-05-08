
# Name table records must not have trailing spaces.

### `name/trailing_spaces`

* *Applies to*: TTF
* *Fontspector can hotfix?*: yes
* *Fontspector can fix sources?*: no

## Rationale

This check ensures that no entries in the name table end in spaces;
                trailing spaces, particularly in font names, can be confusing to users.
                In most cases this can be fixed by removing trailing spaces from the
                metadata fields in the font editor.


## Proposal

* https://github.com/googlefonts/fontbakery/issues/2417


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
