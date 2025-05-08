
# Ensure soft_dotted characters lose their dot when combined with marks that
replace the dot.

### `soft_dotted`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



An accent placed on characters with a "soft dot", like i or j, causes
the dot to disappear.
An explicit dot above can be added where required.
See "Diacritics on i and j" in Section 7.1, "Latin" in The Unicode Standard.

Characters with the Soft_Dotted property are listed in
https://www.unicode.org/Public/UCD/latest/ucd/PropList.txt

See also:
https://googlefonts.github.io/gf-guide/diacritics.html#soft-dotted-glyphs




## Proposal

* https://github.com/fonttools/fontbakery/issues/4059


## Profiles

* googlefonts (in section 'Shaping Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
