
# Check if spacing between words is adequate for display use

### `iso15008/interword_spacing`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



According to ISO 15008, fonts used for in-car displays
should not be too narrow or too wide.

To ensure legibility of this font on in-car information systems,
it is recommended that the space character should have advance width
between 250% and 300% of the space between the letters l and m.

(Note that passing this check does not guarantee compliance with ISO-15008.)




## Proposal

* https://github.com/fonttools/fontbakery/issues/1832 and https://github.com/fonttools/fontbakery/issues/3253


## Profiles

* iso15008 (in section 'Iso15008 Fonts Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
