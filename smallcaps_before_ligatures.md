
# Ensure 'smcp' (small caps) lookups are defined before ligature lookups in the 'GSUB' table.

### `smallcaps_before_ligatures`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


OpenType small caps should be defined before ligature lookups to ensure
proper functionality.

Rainer Erich Scheichelbauer (a.k.a. MekkaBlue) pointed out in a tweet
(https://twitter.com/mekkablue/status/1297486769668132865) that the ordering
of small caps and ligature lookups can lead to bad results such as the example
he provided of the word "WAFFLES" in small caps, but with an unfortunate
lowercase ffl ligature substitution.

This check attempts to detect this kind of mistake.


## Proposal

* https://github.com/fonttools/fontbakery/issues/3020


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
