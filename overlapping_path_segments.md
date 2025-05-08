
# Check there are no overlapping path segments

### `overlapping_path_segments`

* *Applies to*: TTF
* *Fontspector can hotfix?*: no
* *Fontspector can fix sources?*: no

## Rationale



Some rasterizers encounter difficulties when rendering glyphs with
overlapping path segments.

A path segment is a section of a path defined by two on-curve points.
When two segments share the same coordinates, they are considered
overlapping.




## Proposal

* https://github.com/google/fonts/issues/7594#issuecomment-2401909084


## Profiles

* googlefonts (in section 'Outline Checks')


<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added
below this comment.
-->
