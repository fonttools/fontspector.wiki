
# Ensure VFs do not contain (yet) the ital axis.

### `varfont/unsupported_axes`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


The 'ital' axis is not supported yet in Google Chrome.

For the time being, we need to ensure that VFs do not contain this axis.
Once browser support is better, we can deprecate this check.

For more info regarding browser support, see:
https://arrowtype.github.io/vf-slnt-test/



## Proposal

* https://github.com/fonttools/fontbakery/issues/2866


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
