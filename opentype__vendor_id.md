
# Check OS/2 achVendID against configuration

### `opentype/vendor_id`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


When a font project's Vendor ID is specified explicitly on FontBakery's
configuration file, all binaries must have a matching vendor identifier
value in the OS/2 table.



## Proposal

* https://github.com/fonttools/fontbakery/pull/3941


## Profiles

* opentype (in section 'Opentype Specification Checks')

* universal (in section 'Opentype Specification Checks')

* googlefonts (in section 'Opentype Specification Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
