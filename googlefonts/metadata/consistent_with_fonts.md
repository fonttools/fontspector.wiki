
# Check METADATA.pb parses correctly

### `googlefonts/metadata/consistent_with_fonts`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


The purpose of this check is to ensure that the information in the METADATA.pb file
is consistent with the font binaries in the font family.

This subsumes the following fontbakery checks:

- googlefonts/metadata/filenames
- googlefonts/metadata/canonical_style_names
- googlefonts/metadata/valid_full_name_values
- googlefonts/metadata/nameid/post_script_name



## Proposal

* https://github.com/fonttools/fontbakery/issues/2597 and https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* googlefonts (in section 'Metadata Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
