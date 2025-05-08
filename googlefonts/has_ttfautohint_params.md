
# Font has ttfautohint params?

### `googlefonts/has_ttfautohint_params`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



It is critically important that all static TTFs in the Google Fonts API
which were autohinted with ttfautohint store their TTFAutohint args in
the 'name' table, so that an automated solution can be made to
replicate the hinting on subsets, etc.




## Proposal

* https://github.com/fonttools/fontbakery/issues/1773


## Profiles

* googlefonts (in section 'Font File Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
