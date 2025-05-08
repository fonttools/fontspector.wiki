
# Fonts have equal codepoint coverage?

### `googlefonts/family/equal_codepoint_coverage`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale

For a given family, all fonts must have the same codepoint coverage.
                This is because we want to avoid the situation where, for example,
                a character is present in a regular font but missing in the italic
                style; turning on italic would cause the character to be rendered
                either as a fake italic (auto-slanted) or to show tofu.


## Proposal

* https://github.com/fonttools/fontbakery/issues/4180


## Profiles

* googlefonts (in section 'Family Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
