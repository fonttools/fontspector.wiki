
# Directory name in GFonts repo structure must
    match NameID 1 of the regular.

### `googlefonts/repo/dirname_matches_nameid_1`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



For static fonts, we expect to name the directory in google/fonts
according to the NameID 1 of the regular font, all lower case with
no hyphens or spaces. This check verifies that the directory
name matches our expectations.




## Proposal

* https://github.com/fonttools/fontbakery/issues/2302


## Profiles

* googlefonts (in section 'Repository Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
