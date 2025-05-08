
# Fonts have consistent PANOSE family type?

### `opentype/family/panose_familytype`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


The [PANOSE value](https://monotype.github.io/panose/) in the OS/2 table is a
way of classifying a font based on its visual appearance and characteristics.

The first field in the PANOSE classification is the family type: 2 means Latin
Text, 3 means Latin Script, 4 means Latin Decorative, 5 means Latin Symbol.
This check ensures that within a family, all fonts have the same family type.



## Proposal

* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
