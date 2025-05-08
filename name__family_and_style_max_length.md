
# Combined length of family and style must not exceed 32 characters.

### `name/family_and_style_max_length`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


This check ensures that the length of name table entries is not
too long, as this causes problems in some environments.



## Proposals

* https://github.com/fonttools/fontbakery/issues/1488
* https://github.com/fonttools/fontbakery/issues/2179


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
