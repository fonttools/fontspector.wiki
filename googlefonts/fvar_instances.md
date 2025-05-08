
# Check variable font instances

### `googlefonts/fvar_instances`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



Check a font's fvar instance coordinates comply with our guidelines:
https://googlefonts.github.io/gf-guide/variable.html#fvar-instances

This check is skipped for fonts that have a Morph (MORF) axis
since we allow users to define their own custom instances.




## Proposal

* https://github.com/fonttools/fontbakery/pull/3800


## Profiles

* googlefonts (in section 'Font File Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
