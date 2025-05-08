
# Checking OS/2 usWinAscent & usWinDescent

### `family/win_ascent_and_descent`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


A font's winAscent and winDescent values should be greater than or equal to
the head table's yMax, abs(yMin) values. If they are less than these values,
clipping can occur on Windows platforms
(https://github.com/RedHatBrand/Overpass/issues/33).

If the font includes tall/deep writing systems such as Arabic or Devanagari,
the winAscent and winDescent can be greater than the yMax and absolute yMin
values to accommodate vowel marks.

When the 'win' Metrics are significantly greater than the UPM, the linespacing
can appear too loose. To counteract this, enabling the OS/2 fsSelection
bit 7 (Use_Typo_Metrics), will force Windows to use the OS/2 'typo' values
instead. This means the font developer can control the linespacing with
the 'typo' values, whilst avoiding clipping by setting the 'win' values to
values greater than the yMax and absolute yMin.



## Proposal

* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* universal (in section 'Universal Profile Checks')

* googlefonts (in section 'Universal Profile Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
