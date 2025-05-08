
# A static fonts directory, if present, must contain manually hinted fonts

### `googlefonts/repo/vf_has_static_fonts`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


Variable font family directories kept in the google/fonts git repo may include
a static/ subdir containing static fonts, if manual hinting is used on
these fonts. Otherwise, the directory should be removed.



## Proposal

* https://github.com/fonttools/fontbakery/issues/2654


## Profiles

* googlefonts (in section 'Repository Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
