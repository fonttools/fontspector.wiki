
# DESCRIPTION.en_us.html should end in a linebreak.

### `googlefonts/description/eof_linebreak`

* *Applies to*: DESC
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale


Some older text-handling tools sometimes misbehave if the last line of data
in a text file is not terminated with a newline character (also known as '\n').

We know that this is a very small detail, but for the sake of keeping all
DESCRIPTION.en_us.html files uniformly formatted throughout the GFonts
collection, we chose to adopt the practice of placing this final linebreak
character on them.



## Proposal

* https://github.com/fonttools/fontbakery/issues/2879


## Profiles

* googlefonts (in section 'Description Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
