
# Are there caret positions declared for every ligature?

### `ligature_carets`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



All ligatures in a font must have corresponding caret (text cursor) positions
defined in the GDEF table, otherwhise, users may experience issues with
caret rendering.

If using GlyphsApp or UFOs, ligature carets can be defined as anchors with
names starting with `caret_`. These can be compiled with fontmake as of
version v2.4.0.




## Proposal

* https://github.com/fonttools/fontbakery/issues/1225


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
