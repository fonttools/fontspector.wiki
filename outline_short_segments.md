
# Are any segments inordinately short?

### `outline_short_segments`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



This check looks for outline segments which seem particularly short (less
than 0.6% of the overall path length).

This check is not run for variable fonts, as they may legitimately have
short segments. As this check is liable to generate significant numbers
of false positives, it will pass if there are more than
100 reported short segments.




## Proposal

* https://github.com/fonttools/fontbakery/pull/3088


## Profiles

* googlefonts (in section 'Outline Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
