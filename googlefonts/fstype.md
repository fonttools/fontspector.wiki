
# Checking OS/2 fsType does not impose restrictions.

### `googlefonts/fstype`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



The fsType in the OS/2 table is a legacy DRM-related field. Fonts in the
Google Fonts collection must have it set to zero (also known as
"Installable Embedding"). This setting indicates that the fonts can be
embedded in documents and permanently installed by applications on
remote systems.

More detailed info is available at:
https://docs.microsoft.com/en-us/typography/opentype/spec/os2#fstype




## Proposal

* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* googlefonts (in section 'Font File Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
