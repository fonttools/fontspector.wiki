
# Description strings in the name table must not exceed 200 characters.

### `googlefonts/name/description_max_length`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



An old FontLab version had a bug which caused it to store copyright notices
in nameID 10 entries.

In order to detect those and distinguish them from actual legitimate usage of
this name table entry, we expect that such strings do not exceed a reasonable
length of 200 chars.

Longer strings are likely instances of the FontLab bug.




## Proposal

* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* googlefonts (in section 'Font File Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
