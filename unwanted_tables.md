
# Are there unwanted tables?

### `unwanted_tables`

* *Applies to*: TTF
* *Fontspector can hotfix?*: yes
* *Fontspector can fix sources?*: no

## Rationale

Some font editors store source data in their own SFNT tables, and these can sometimes sneak into final release files, which should only have OpenType spec tables.


## Proposal

* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
