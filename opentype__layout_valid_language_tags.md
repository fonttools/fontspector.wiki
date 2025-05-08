
# Does the font have any invalid language tags?

### `opentype/layout_valid_language_tags`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


Incorrect language tags can be indications of typos, leftover debugging code
or questionable approaches, or user error in the font editor. Such typos can
cause features and language support to fail to work as intended.



## Proposal

* https://github.com/fonttools/fontbakery/issues/3355


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
