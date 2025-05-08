
# Description strings in the name table must not contain copyright info

### `name/no_copyright_on_description`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


The name table in a font file contains strings about the font;
there are entries for a copyright field and a description. If the
copyright entry is being used correctly, then there should not
be any copyright information in the description entry.



## Proposal

* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
