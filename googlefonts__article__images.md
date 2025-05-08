
# Validate size, and resolution of article images,
and ensure article page has minimum length and includes visual assets.

### `googlefonts/article/images`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



The purpose of this check is to ensure images (either raster or vector files)
are not excessively large in filesize and resolution.

These constraints are loosely based on infrastructure limitations under
default configurations.

It also ensures that the article page has a minimum length and includes
at least one visual asset.




## Proposal

* https://github.com/fonttools/fontbakery/issues/4594


## Profiles

* googlefonts (in section 'Article Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
