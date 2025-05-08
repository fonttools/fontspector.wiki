
# Is this a proper HTML snippet?

### `googlefonts/description/valid_html`

* *Applies to*: DESC
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



Sometimes people write malformed HTML markup. This check should ensure the
file is good.

Additionally, when packaging families for being pushed to the `google/fonts`
git repo, if there is no DESCRIPTION.en_us.html file, some older versions of
the `add_font.py` tool insert a placeholder description file which contains
invalid html. This file needs to either be replaced with an existing
description file or edited by hand.




## Proposals

* https://github.com/fonttools/fontbakery/issues/2664
* https://github.com/fonttools/fontbakery/issues/4829


## Profiles

* googlefonts (in section 'Description Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
