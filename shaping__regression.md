
# Check that texts shape as per expectation

### `shaping/regression`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



Fonts with complex layout rules can benefit from regression tests to ensure
that the rules are behaving as designed. This checks runs a shaping test
suite and compares expected shaping against actual shaping, reporting
any differences.

Shaping test suites should be written by the font engineer and referenced
in the FontBakery configuration file. For more information about write
shaping test files and how to configure FontBakery to read the shaping
test suites, see https://simoncozens.github.io/tdd-for-otl/




## Proposal

* https://github.com/fonttools/fontbakery/pull/3223


## Profiles

* googlefonts (in section 'Shaping Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
