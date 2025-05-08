
# License URL matches License text on name table?

### `googlefonts/name/license_url`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



A known license URL must be provided in the NameID 14 (LICENSE INFO URL)
entry of the name table.

The source of truth for this check is the licensing text found on the NameID 13
entry (LICENSE DESCRIPTION).

The string snippets used for detecting licensing terms are:

- "This Font Software is licensed under the SIL Open Font License, Version 1.1.
  This license is available with a FAQ at: openfontlicense.org"

- "Licensed under the Apache License, Version 2.0"

- "Licensed under the Ubuntu Font Licence 1.0."


Currently accepted licenses are Apache or Open Font License. For a small set of
legacy families the Ubuntu Font License may be acceptable as well.

When in doubt, please choose OFL for new font projects.




## Proposals

* https://github.com/fonttools/fontbakery/issues/4358
* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* googlefonts (in section 'Licensing Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
