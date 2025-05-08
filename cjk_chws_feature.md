
# Does the font contain chws and vchw features?

### `cjk_chws_feature`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


The W3C recommends the addition of chws and vchw features to CJK fonts
to enhance the spacing of glyphs in environments which do not fully support
JLREQ layout rules.

The chws_tool utility (https://github.com/googlefonts/chws_tool) can be used
to add these features automatically.



## Proposal

* https://github.com/fonttools/fontbakery/issues/3363


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
