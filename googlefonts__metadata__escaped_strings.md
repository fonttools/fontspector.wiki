
# Ensure METADATA.pb does not use escaped strings.

### `googlefonts/metadata/escaped_strings`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



In some cases we've seen designer names and other fields with escaped strings
in METADATA files (such as "Juli\303\241n").

Nowadays the strings can be full unicode strings (such as "Julián") and do
not need escaping.

Escaping quotes or double-quotes is fine, though.




## Proposal

* https://github.com/fonttools/fontbakery/issues/2932


## Profiles

* googlefonts (in section 'Metadata Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
