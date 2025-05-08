
# Check that glyph for U+0675 ARABIC LETTER HIGH HAMZA is not a mark.

### `arabic_high_hamza`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


Many fonts incorrectly treat ARABIC LETTER HIGH HAMZA (U+0675) as a variant of
ARABIC HAMZA ABOVE (U+0654) and make it a combining mark of the same size.

But U+0675 is a base letter and should be a variant of ARABIC LETTER HAMZA
(U+0621) but raised slightly above baseline.

Not doing so effectively makes the font useless for Jawi and
possibly Kazakh as well.



## Proposal

* https://github.com/googlefonts/fontbakery/issues/4290


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
