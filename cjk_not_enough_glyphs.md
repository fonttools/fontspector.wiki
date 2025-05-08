
# Any CJK font should contain at least a minimal set of 150 CJK characters.

### `cjk_not_enough_glyphs`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


Kana has 150 characters and it's the smallest CJK writing system.

If a font contains less CJK glyphs than this writing system, we inform the
user that some glyphs may be encoded incorrectly.



## Proposal

* https://github.com/fonttools/fontbakery/pull/3214


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
