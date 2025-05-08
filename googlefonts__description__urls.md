
# URLs on DESCRIPTION file must not display http(s) prefix.

### `googlefonts/description/urls`

* *Applies to*: DESC
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



The snippet of HTML in the DESCRIPTION.en_us.html file is added to the font
family webpage on the Google Fonts website.

Google Fonts has a content formatting policy for that snippet that expects the
text content of anchors not to include the http:// or https:// prefixes.




## Proposals

* https://github.com/fonttools/fontbakery/issues/3497
* https://github.com/fonttools/fontbakery/issues/4283


## Profiles

* googlefonts (in section 'Description Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
