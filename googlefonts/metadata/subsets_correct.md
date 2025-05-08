
# METADATA.pb subsets are correct?

### `googlefonts/metadata/subsets_correct`

* *Applies to*: MDPB
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


The subsets fields in METADATA.pb must not contain any subsets
for which the font has zero codepoints, and should contain all
the subsets which the font does support. 'menu' and 'latin' should
be declared for all fonts, there should be be at most one CJK
subset declared, and the subsets must appear in alphabetical order.



## Proposal

* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* googlefonts (in section 'Metadata Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
