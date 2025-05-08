
# Verify that family names in the name table are consistent across all fonts in the family. Checks Typographic Family name (nameID 16) if present, otherwise uses Font Family name (nameID 1)

### `opentype/family/consistent_family_name`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


Per the OpenType spec:

* "...many existing applications that use this pair of names assume that a
  Font Family name is shared by at most four fonts that form a font
  style-linking group"

* "For extended typographic families that includes fonts other than the
  four basic styles(regular, italic, bold, bold italic), it is strongly
  recommended that name IDs 16 and 17 be used in fonts to create an
  extended, typographic grouping."

* "If name ID 16 is absent, then name ID 1 is considered to be the
  typographic family name."

https://learn.microsoft.com/en-us/typography/opentype/spec/name

Fonts within a font family all must have consistent names
in the Typographic Family name (nameID 16)
or Font Family name (nameID 1), depending on which it uses.

Inconsistent font/typographic family names across fonts in a family
can result in unexpected behaviors, such as broken style linking.



## Proposal

* https://github.com/fonttools/fontbakery/issues/4112


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
