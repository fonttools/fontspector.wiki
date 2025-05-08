
# Check for codepoints not covered by METADATA subsets.

### `googlefonts/metadata/unreachable_subsetting`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



This check ensures that all encoded glyphs in the font are covered by a
subset declared in the METADATA.pb. Google Fonts splits the font into
a set of subset fonts based on the contents of the `subsets` field and
the subset definitions in the `glyphsets` repository.

Any encoded glyphs which are not by any of these subset definitions
will not be served in the subsetted fonts, and so will be unreachable to
the end user.




## Proposal

* https://github.com/fonttools/fontbakery/issues/4097 and https://github.com/fonttools/fontbakery/pull/4273


## Profiles

* googlefonts (in section 'Metadata Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
