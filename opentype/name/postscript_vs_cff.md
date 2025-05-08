
# CFF table FontName must match name table ID 6 (PostScript name).

### `opentype/name/postscript_vs_cff`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


The PostScript name entries in the font's 'name' table should match
the FontName string in the 'CFF ' table.

The 'CFF ' table has a lot of information that is duplicated in other tables.
This information should be consistent across tables, because there's
no guarantee which table an app will get the data from.



## Proposal

* https://github.com/fonttools/fontbakery/pull/2229


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
