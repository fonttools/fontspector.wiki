
# Check a font's STAT table contains compulsory Axis Values.

### `googlefonts/STAT/compulsory_axis_values`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



Check a font's STAT table contains compulsory Axis Values which exist
in the Google Fonts Axis Registry.

We cannot determine what Axis Values the user will set for axes such as
opsz, GRAD since these axes are unique for each font so we'll skip them.




## Proposal

* https://github.com/fonttools/fontbakery/pull/3800


## Profiles

* googlefonts (in section 'Font File Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
