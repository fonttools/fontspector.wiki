
# Verify that each group of fonts with the same nameID 1 has maximum of 4 fonts.

### `opentype/family/max_4_fonts_per_family_name`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


Per the OpenType spec:

'The Font Family name [...] should be shared among at most four fonts that
differ only in weight or style [...]'



## Proposal

* https://github.com/fonttools/fontbakery/pull/2372


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
