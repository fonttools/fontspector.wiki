
# Does the font have any invalid feature tags?

### `opentype/layout_valid_feature_tags`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


Incorrect tags can be indications of typos, leftover debugging code
or questionable approaches, or user error in the font editor. Such typos can
cause features and language support to fail to work as intended.

Font vendors may use private tags to identify private features. These tags
must be four uppercase letters (A-Z) with no punctuation, spaces, or numbers.



## Proposal

* https://github.com/fonttools/fontbakery/issues/3355


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
