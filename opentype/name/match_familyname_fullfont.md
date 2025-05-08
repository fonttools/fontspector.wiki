
# Does full font name begin with the font family name?

### `opentype/name/match_familyname_fullfont`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


The FULL_FONT_NAME entry in the ‘name’ table should start with the same string
as the Family Name (FONT_FAMILY_NAME, TYPOGRAPHIC_FAMILY_NAME or
WWS_FAMILY_NAME).

If the Family Name is not included as the first part of the Full Font Name, and
the user embeds the font in a document using a Microsoft Office app, the app
will fail to render the font when it opens the document again.

NOTE: Up until version 1.5, the OpenType spec included the following exception
in the definition of Full Font Name:

"An exception to the [above] definition of Full font name is for Microsoft
platform strings for CFF OpenType fonts: in this case, the Full font name
string must be identical to the PostScript FontName in the CFF Name INDEX."

https://docs.microsoft.com/en-us/typography/opentype/otspec150/name#name-ids



## Proposal

* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
