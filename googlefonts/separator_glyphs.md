
# Font has correct separator glyphs?

### `googlefonts/separator_glyphs`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


U+2028 and U+2029 should be present; otherwise tofu is displayed.
(whitespace_ink will check that they are empty)



## Proposal

* https://github.com/fonttools/fontspector/issues/93


## Profiles

* googlefonts (in section 'Glyphset Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
