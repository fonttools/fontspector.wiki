# List of checks

* [A static fonts directory, if present, must contain manually hinted fonts](googlefonts__repo__vf_has_static_fonts.md) (`googlefonts__repo__vf_has_static_fonts`)

* [All fvar axes have a correspondent Axis Record on STAT table?](opentype__varfont__STAT_axis_record_for_each_axis.md) (`opentype__varfont__STAT_axis_record_for_each_axis`)

* [All name entries referenced by fvar instances exist on the name table?](fvar_name_entries.md) (`fvar_name_entries`)

* [All tabular figures must have the same width across the RIBBI-family.](googlefonts__family__tnum_horizontal_metrics.md) (`googlefonts__family__tnum_horizontal_metrics`)

* [Any CJK font should contain at least a minimal set of 150 CJK characters.](cjk_not_enough_glyphs.md) (`cjk_not_enough_glyphs`)

* [Are any segments inordinately short?](outline_short_segments.md) (`outline_short_segments`)

* [Are there any misaligned on-curve points?](outline_alignment_miss.md) (`outline_alignment_miss`)

* [Are there caret positions declared for every ligature?](ligature_carets.md) (`ligature_carets`)

* [Are there disallowed characters in the NAME table?](name__char_restrictions.md) (`name__char_restrictions`)

* [Are there unwanted Apple tables?](unwanted_aat_tables.md) (`unwanted_aat_tables`)

* [Are there unwanted tables?](unwanted_tables.md) (`unwanted_tables`)

* [Axes and named instances fall within correct ranges?](opentype__fvar__axis_ranges_correct.md) (`opentype__fvar__axis_ranges_correct`)

* [Axes and named instances fall within correct ranges?](opentype__fvar__regular_coords_correct.md) (`opentype__fvar__regular_coords_correct`)

* [CFF table FontName must match name table ID 6 (PostScript name).](opentype__name__postscript_vs_cff.md) (`opentype__name__postscript_vs_cff`)

* [Check GDEF mark glyph class doesn't have characters that are not marks.](opentype__GDEF_non_mark_chars.md) (`opentype__GDEF_non_mark_chars`)

* [Check Google Fonts glyph coverage.](googlefonts__glyph_coverage.md) (`googlefonts__glyph_coverage`)

* [Check METADATA.pb font weights are correct.](googlefonts__metadata__weightclass.md) (`googlefonts__metadata__weightclass`)

* [Check METADATA.pb includes production subsets.](googlefonts__metadata__includes_production_subsets.md) (`googlefonts__metadata__includes_production_subsets`)

* [Check METADATA.pb parses correctly](googlefonts__metadata__consistent_with_fonts.md) (`googlefonts__metadata__consistent_with_fonts`)

* [Check METADATA.pb parses correctly](googlefonts__metadata__validate.md) (`googlefonts__metadata__validate`)

* [Check OFL body text is correct.](googlefonts__license__OFL_body_text.md) (`googlefonts__license__OFL_body_text`)

* [Check OS/2 achVendID against configuration](opentype__vendor_id.md) (`opentype__vendor_id`)

* [Check a font's STAT table contains compulsory Axis Values.](googlefonts__STAT__compulsory_axis_values.md) (`googlefonts__STAT__compulsory_axis_values`)

* [Check accent of Lcaron, dcaron, lcaron, tcaron](alt_caron.md) (`alt_caron`)

* [Check axis ordering on the STAT table.](googlefonts__STAT__axis_order.md) (`googlefonts__STAT__axis_order`)

* [Check base characters have non-zero advance width.](base_has_width.md) (`base_has_width`)

* [Check code page character ranges](opentype__code_pages.md) (`opentype__code_pages`)

* [Check copyright namerecords match license file.](googlefonts__name__license.md) (`googlefonts__name__license`)

* [Check correctness of STAT table strings](STAT_strings.md) (`STAT_strings`)

* [Check family name for GF Guide compliance.](googlefonts__name__family_name_compliance.md) (`googlefonts__name__family_name_compliance`)

* [Check font contains no unreachable glyphs](unreachable_glyphs.md) (`unreachable_glyphs`)

* [Check font family directory name.](googlefonts__metadata__family_directory_name.md) (`googlefonts__metadata__family_directory_name`)

* [Check font follows the Google Fonts CJK vertical metric schema](googlefonts__cjk_vertical_metrics.md) (`googlefonts__cjk_vertical_metrics`)

* [Check font follows the Google Fonts vertical metric schema](googlefonts__vertical_metrics.md) (`googlefonts__vertical_metrics`)

* [Check font has a license.](googlefonts__family__has_license.md) (`googlefonts__family__has_license`)

* [Check font names are correct](googlefonts__font_names.md) (`googlefonts__font_names`)

* [Check for codepoints not covered by METADATA subsets.](googlefonts__metadata__unreachable_subsetting.md) (`googlefonts__metadata__unreachable_subsetting`)

* [Check for points out of bounds](opentype__points_out_of_bounds.md) (`opentype__points_out_of_bounds`)

* [Check for presence of an ARTICLE.en_us.html file](googlefonts__description__has_article.md) (`googlefonts__description__has_article`)

* [Check glyphs do not have duplicate components which have the same x,y coordinates.](opentype__glyf_non_transformed_duplicate_components.md) (`opentype__glyf_non_transformed_duplicate_components`)

* [Check glyphs in mark glyph class are non-spacing.](opentype__GDEF_spacing_marks.md) (`opentype__GDEF_spacing_marks`)

* [Check hhea.caretSlopeRise and hhea.caretSlopeRun](opentype__caret_slope.md) (`opentype__caret_slope`)

* [Check if 0.10 <= (stem width / ascender) <= 0.82](iso15008__stem_width.md) (`iso15008__stem_width`)

* [Check if 0.65 => (H width / H height) => 0.80](iso15008__proportions.md) (`iso15008__proportions`)

* [Check if each glyph has the recommended amount of contours.](contour_count.md) (`contour_count`)

* [Check if spacing between characters is adequate for display use](iso15008__intercharacter_spacing.md) (`iso15008__intercharacter_spacing`)

* [Check if spacing between lines is adequate for display use](iso15008__interline_spacing.md) (`iso15008__interline_spacing`)

* [Check if spacing between words is adequate for display use](iso15008__interword_spacing.md) (`iso15008__interword_spacing`)

* [Check if the axes match between the font and the Google Fonts version.](googlefonts__axes_match.md) (`googlefonts__axes_match`)

* [Check if the vertical metrics of a CJK family are similar to the same
family hosted on Google Fonts.](googlefonts__cjk_vertical_metrics_regressions.md) (`googlefonts__cjk_vertical_metrics_regressions`)

* [Check if the vertical metrics of a family are similar to the same
family hosted on Google Fonts.](googlefonts__vertical_metrics_regressions.md) (`googlefonts__vertical_metrics_regressions`)

* [Check license file has good copyright string.](googlefonts__license__OFL_copyright.md) (`googlefonts__license__OFL_copyright`)

* [Check mark characters are in GDEF mark glyph class.](opentype__GDEF_mark_chars.md) (`opentype__GDEF_mark_chars`)

* [Check math signs have the same width.](math_signs_width.md) (`math_signs_width`)

* [Check name ID 25 to end with "Italic" for Italic VFs.](googlefonts__metadata__valid_nameid25.md) (`googlefonts__metadata__valid_nameid25`)

* [Check name table IDs 1, 2, 16, 17 to conform to Italic style.](name__italic_names.md) (`name__italic_names`)

* [Check name table for empty records.](opentype__name__empty_records.md) (`opentype__name__empty_records`)

* [Check samples can be rendered](googlefonts__metadata__can_render_samples.md) (`googlefonts__metadata__can_render_samples`)

* [Check tabular widths don't have kerning.](tabular_kerning.md) (`tabular_kerning`)

* [Check that Arabic spacing symbols U+FBB2–FBC1 aren't classified as marks.](arabic_spacing_symbols.md) (`arabic_spacing_symbols`)

* [Check that METADATA.pb family values are all the same.](googlefonts__metadata__familyname.md) (`googlefonts__metadata__familyname`)

* [Check that OS/2.fsSelection bold & italic settings are unique for each NameID1](opentype__family__bold_italic_unique_for_nameid1.md) (`opentype__family__bold_italic_unique_for_nameid1`)

* [Check that family axis ranges are identical](opentype__varfont__family_axis_ranges.md) (`opentype__varfont__family_axis_ranges`)

* [Check that format 12 cmap subtables are correctly constituted.](cmap__format_12.md) (`cmap__format_12`)

* [Check that glyph for U+0675 ARABIC LETTER HIGH HAMZA is not a mark.](arabic_high_hamza.md) (`arabic_high_hamza`)

* [Check that legacy accents aren't used in composite glyphs.](legacy_accents.md) (`legacy_accents`)

* [Check that no forbidden glyphs are found while shaping](shaping__forbidden.md) (`shaping__forbidden`)

* [Check that texts shape as per expectation](shaping__regression.md) (`shaping__regression`)

* [Check that variable fonts have an HVAR table.](googlefonts__varfont__has_HVAR.md) (`googlefonts__varfont__has_HVAR`)

* [Check the OS/2 usWeightClass is appropriate for the font's best SubFamily name.](googlefonts__weightclass.md) (`googlefonts__weightclass`)

* [Check the description doesn't contain unsupported html elements](googlefonts__description__has_unsupported_elements.md) (`googlefonts__description__has_unsupported_elements`)

* [Check the direction of the outermost contour in each glyph](outline_direction.md) (`outline_direction`)

* [Check there are no overlapping path segments](overlapping_path_segments.md) (`overlapping_path_segments`)

* [Check variable font instances](googlefonts__fvar_instances.md) (`googlefonts__fvar_instances`)

* [Checking OS/2 Metrics match hhea Metrics.](os2_metrics_match_hhea.md) (`os2_metrics_match_hhea`)

* [Checking OS/2 achVendID.](googlefonts__vendor_id.md) (`googlefonts__vendor_id`)

* [Checking OS/2 fsSelection value.](opentype__fsselection.md) (`opentype__fsselection`)

* [Checking OS/2 fsSelection value.](opentype__xavgcharwidth.md) (`opentype__xavgcharwidth`)

* [Checking OS/2 fsType does not impose restrictions.](googlefonts__fstype.md) (`googlefonts__fstype`)

* [Checking OS/2 usWinAscent & usWinDescent](family__win_ascent_and_descent.md) (`family__win_ascent_and_descent`)

* [Checking STAT table entries in static fonts.](STAT_in_statics.md) (`STAT_in_statics`)

* [Checking Vertical Metric linegaps.](linegaps.md) (`linegaps`)

* [Checking correctness of monospaced metadata.](opentype__monospace.md) (`opentype__monospace`)

* [Checking direction of slnt axis angles](opentype__slant_direction.md) (`opentype__slant_direction`)

* [Checking file is named canonically.](googlefonts__canonical_filename.md) (`googlefonts__canonical_filename`)

* [Checking font version fields (head and name table).](opentype__font_version.md) (`opentype__font_version`)

* [Checking head.macStyle value.](opentype__mac_style.md) (`opentype__mac_style`)

* [Checking if OS/2 usWeightClass matches fvar.](opentype__weight_class_fvar.md) (`opentype__weight_class_fvar`)

* [Checking post.italicAngle value.](opentype__italic_angle.md) (`opentype__italic_angle`)

* [Checking that the typoAscender exceeds the yMax of the /Agrave.](typoascender_exceeds_Agrave.md) (`typoascender_exceeds_Agrave`)

* [Checking unitsPerEm value is reasonable.](opentype__unitsperem.md) (`opentype__unitsperem`)

* [Color layers should have a minimum brightness.](color_cpal_brightness.md) (`color_cpal_brightness`)

* [Combined length of family and style must not exceed 32 characters.](name__family_and_style_max_length.md) (`name__family_and_style_max_length`)

* [Copyright notice on METADATA.pb should not contain 'Reserved Font Name'.](googlefonts__metadata__reserved_font_name.md) (`googlefonts__metadata__reserved_font_name`)

* [Copyright notices match canonical pattern in fonts](googlefonts__font_copyright.md) (`googlefonts__font_copyright`)

* [DESCRIPTION.en_us.html must have more than 200 bytes.](googlefonts__description__min_length.md) (`googlefonts__description__min_length`)

* [DESCRIPTION.en_us.html should end in a linebreak.](googlefonts__description__eof_linebreak.md) (`googlefonts__description__eof_linebreak`)

* [Description strings in the name table must not contain copyright info](name__no_copyright_on_description.md) (`name__no_copyright_on_description`)

* [Description strings in the name table must not exceed 200 characters.](googlefonts__name__description_max_length.md) (`googlefonts__name__description_max_length`)

* [Detect any interpolation issues in the font.](interpolation_issues.md) (`interpolation_issues`)

* [Directory name in GFonts repo structure must
    match NameID 1 of the regular.](googlefonts__repo__dirname_matches_nameid_1.md) (`googlefonts__repo__dirname_matches_nameid_1`)

* [Do any segments have colinear vectors?](outline_colinear_vectors.md) (`outline_colinear_vectors`)

* [Do outlines contain any jaggy segments?](outline_jaggy_segments.md) (`outline_jaggy_segments`)

* [Do outlines contain any semi-vertical or semi-horizontal lines?](outline_semi_vertical.md) (`outline_semi_vertical`)

* [Does DESCRIPTION file contain a upstream Git repo URL?](googlefonts__description__git_url.md) (`googlefonts__description__git_url`)

* [Does DESCRIPTION file contain broken links?](googlefonts__description__broken_links.md) (`googlefonts__description__broken_links`)

* [Does GPOS table have kerning information?](gpos_kerning_info.md) (`gpos_kerning_info`)

* [Does METADATA.pb copyright field contain broken links?](googlefonts__metadata__broken_links.md) (`googlefonts__metadata__broken_links`)

* [Does font file include unacceptable control character glyphs?](control_chars.md) (`control_chars`)

* [Does full font name begin with the font family name?](opentype__name__match_familyname_fullfont.md) (`opentype__name__match_familyname_fullfont`)

* [Does the font contain a soft hyphen?](soft_hyphen.md) (`soft_hyphen`)

* [Does the font contain chws and vchw features?](cjk_chws_feature.md) (`cjk_chws_feature`)

* [Does the font have any invalid feature tags?](opentype__layout_valid_feature_tags.md) (`opentype__layout_valid_feature_tags`)

* [Does the font have any invalid language tags?](opentype__layout_valid_language_tags.md) (`opentype__layout_valid_language_tags`)

* [Does the font have any invalid script tags?](opentype__layout_valid_script_tags.md) (`opentype__layout_valid_script_tags`)

* [Does the number of glyphs in the loca table match the maxp table?](opentype__loca__maxp_num_glyphs.md) (`opentype__loca__maxp_num_glyphs`)

* [Each font in a family must have the same set of vertical metrics values.](family__vertical_metrics.md) (`family__vertical_metrics`)

* [Ensure 'smcp' (small caps) lookups are defined before ligature lookups in the 'GSUB' table.](smallcaps_before_ligatures.md) (`smallcaps_before_ligatures`)

* [Ensure Italic styles have Roman counterparts.](googlefonts__family__italics_have_roman_counterparts.md) (`googlefonts__family__italics_have_roman_counterparts`)

* [Ensure METADATA.pb category field is valid.](googlefonts__metadata__category.md) (`googlefonts__metadata__category`)

* [Ensure METADATA.pb does not use escaped strings.](googlefonts__metadata__escaped_strings.md) (`googlefonts__metadata__escaped_strings`)

* [Ensure Stylistic Sets have description.](stylisticset_description.md) (`stylisticset_description`)

* [Ensure VFs do not contain (yet) the ital axis.](varfont__unsupported_axes.md) (`varfont__unsupported_axes`)

* [Ensure VFs have 'ital' STAT axis.](opentype__STAT__ital_axis.md) (`opentype__STAT__ital_axis`)

* [Ensure VFs with duplexed axes do not vary horizontal advance.](varfont__duplexed_axis_reflow.md) (`varfont__duplexed_axis_reflow`)

* [Ensure component transforms do not perform scaling or rotation.](transformed_components.md) (`transformed_components`)

* [Ensure dotted circle glyph is present and can attach marks.](dotted_circle.md) (`dotted_circle`)

* [Ensure files are not too large.](file_size.md) (`file_size`)

* [Ensure font can render its own name.](googlefonts__render_own_name.md) (`googlefonts__render_own_name`)

* [Ensure font doesn't have Mac name table entries (platform=1).](no_mac_entries.md) (`no_mac_entries`)

* [Ensure font has the expected color font tables.](googlefonts__color_fonts.md) (`googlefonts__color_fonts`)

* [Ensure fonts have ScriptLangTags declared on the 'meta' table.](googlefonts__meta__script_lang_tags.md) (`googlefonts__meta__script_lang_tags`)

* [Ensure glyphs do not have components which are themselves components.](nested_components.md) (`nested_components`)

* [Ensure indic fonts have the Indian Rupee Sign glyph.](rupee.md) (`rupee`)

* [Ensure no GPOS7 lookups are present.](gpos7.md) (`gpos7`)

* [Ensure small caps glyphs are available](missing_small_caps_glyphs.md) (`missing_small_caps_glyphs`)

* [Ensure smart dropout control is enabled in "prep" table instructions.](smart_dropout.md) (`smart_dropout`)

* [Ensure soft_dotted characters lose their dot when combined with marks that
replace the dot.](soft_dotted.md) (`soft_dotted`)

* [Ensure that all variable font files have the same set of axes and axis ranges.](varfont__consistent_axes.md) (`varfont__consistent_axes`)

* [Ensure that the font can be rasterized by FreeType.](freetype_rasterizer.md) (`freetype_rasterizer`)

* [Ensure the font supports case swapping for all its glyphs.](case_mapping.md) (`case_mapping`)

* [Ensure the font's instances are in the correct order.](varfont__instances_in_order.md) (`varfont__instances_in_order`)

* [Ensure there is a regular style defined in METADATA.pb.](googlefonts__metadata__has_regular.md) (`googlefonts__metadata__has_regular`)

* [Ensure variable fonts include an avar table.](mandatory_avar_table.md) (`mandatory_avar_table`)

* [Familyname must be unique according to namecheck.fontdata.com](fontdata_namecheck.md) (`fontdata_namecheck`)

* [Font contains '.notdef' as its first glyph?](mandatory_glyphs.md) (`mandatory_glyphs`)

* [Font contains all required tables?](required_tables.md) (`required_tables`)

* [Font contains glyphs for whitespace characters?](whitespace_glyphs.md) (`whitespace_glyphs`)

* [Font contains unique glyph names?](unique_glyphnames.md) (`unique_glyphnames`)

* [Font follows the family naming recommendations?](opentype__family_naming_recommendations.md) (`opentype__family_naming_recommendations`)

* [Font has all mandatory 'name' table entries?](googlefonts__name__mandatory_entries.md) (`googlefonts__name__mandatory_entries`)

* [Font has correct post table version?](opentype__post_table_version.md) (`opentype__post_table_version`)

* [Font has correct separator glyphs?](googlefonts__separator_glyphs.md) (`googlefonts__separator_glyphs`)

* [Font has old ttfautohint applied?](googlefonts__old_ttfautohint.md) (`googlefonts__old_ttfautohint`)

* [Font has the proper sfntVersion value?](sfnt_version.md) (`sfnt_version`)

* [Font has ttfautohint params?](googlefonts__has_ttfautohint_params.md) (`googlefonts__has_ttfautohint_params`)

* [Fonts have consistent PANOSE family type?](opentype__family__panose_familytype.md) (`opentype__family__panose_familytype`)

* [Fonts have consistent underline thickness?](opentype__family__underline_thickness.md) (`opentype__family__underline_thickness`)

* [Fonts have equal codepoint coverage?](googlefonts__family__equal_codepoint_coverage.md) (`googlefonts__family__equal_codepoint_coverage`)

* [Glyph names are all valid?](valid_glyphnames.md) (`valid_glyphnames`)

* [Is the Grid-fitting and Scan-conversion Procedure ('gasp') table
set to optimize rendering?](googlefonts__gasp.md) (`googlefonts__gasp`)

* [Is there any unused data at the end of the glyf table?](opentype__glyf_unused_data.md) (`opentype__glyf_unused_data`)

* [Is this a proper HTML snippet?](googlefonts__description__valid_html.md) (`googlefonts__description__valid_html`)

* [Letters in font have glyphs that are not empty?](empty_letters.md) (`empty_letters`)

* [License URL matches License text on name table?](googlefonts__name__license_url.md) (`googlefonts__name__license_url`)

* [METADATA.pb license is "APACHE2", "UFL" or "OFL"?](googlefonts__metadata__license.md) (`googlefonts__metadata__license`)

* [METADATA.pb subsets are correct?](googlefonts__metadata__subsets_correct.md) (`googlefonts__metadata__subsets_correct`)

* [METADATA.pb: Check URL on copyright string is the same as in repository_url field.](googlefonts__metadata__consistent_repo_urls.md) (`googlefonts__metadata__consistent_repo_urls`)

* [METADATA.pb: Check for primary_script](googlefonts__metadata__primary_script.md) (`googlefonts__metadata__primary_script`)

* [METADATA.pb: Copyright notice is the same in all fonts?](googlefonts__metadata__copyright.md) (`googlefonts__metadata__copyright`)

* [METADATA.pb: Designers are listed correctly on the Google Fonts catalog?](googlefonts__metadata__designer_profiles.md) (`googlefonts__metadata__designer_profiles`)

* [METADATA.pb: Regular should be 400.](googlefonts__metadata__regular_is_400.md) (`googlefonts__metadata__regular_is_400`)

* [Make sure all font files have the same version value.](opentype__family__equal_font_versions.md) (`opentype__family__equal_font_versions`)

* [Make sure family name does not begin with a digit.](googlefonts__name__familyname_first_char.md) (`googlefonts__name__familyname_first_char`)

* [MaxAdvanceWidth is consistent with values in the Hmtx and Hhea tables?](opentype__maxadvancewidth.md) (`opentype__maxadvancewidth`)

* [Name table ID 6 (PostScript name) must be consistent across platforms.](opentype__name__postscript_name_consistency.md) (`opentype__name__postscript_name_consistency`)

* [Name table entries should not contain line-breaks.](googlefonts__name__line_breaks.md) (`googlefonts__name__line_breaks`)

* [Name table records must not have trailing spaces.](name__trailing_spaces.md) (`name__trailing_spaces`)

* [Name table strings must not contain the string 'Reserved Font Name'.](googlefonts__name__rfn.md) (`googlefonts__name__rfn`)

* [OS/2.fsSelection bit 7 (USE_TYPO_METRICS) is set in all fonts.](googlefonts__use_typo_metrics.md) (`googlefonts__use_typo_metrics`)

* [PPEM must be an integer on hinted fonts.](integer_ppem_if_hinted.md) (`integer_ppem_if_hinted`)

* [PostScript name follows OpenType specification requirements?](opentype__postscript_name.md) (`opentype__postscript_name`)

* [Put an empty glyph on GID 1 right after the .notdef glyph for COLRv0 fonts.](empty_glyph_on_gid1_for_colrv0.md) (`empty_glyph_on_gid1_for_colrv0`)

* [Shapes languages in all GF glyphsets.](googlefonts__glyphsets__shape_languages.md) (`googlefonts__glyphsets__shape_languages`)

* [Show hinting filesize impact.](hinting_impact.md) (`hinting_impact`)

* [Space and non-breaking space have the same width?](whitespace_widths.md) (`whitespace_widths`)

* [Stricter unitsPerEm criteria for Google Fonts.](googlefonts__unitsperem.md) (`googlefonts__unitsperem`)

* [Tofu should not be shown in sample texts.](googlefonts__tofu.md) (`googlefonts__tofu`)

* [Typographic Family name consistency.](typographic_family_name.md) (`typographic_family_name`)

* [URLs on DESCRIPTION file must not display http(s) prefix.](googlefonts__description__urls.md) (`googlefonts__description__urls`)

* [VTT or Volt Source Data must not be present.](vtt_volt_data.md) (`vtt_volt_data`)

* [Validate METADATA.pb axes values.](googlefonts__metadata__axes.md) (`googlefonts__metadata__axes`)

* [Validate STAT particle names and values match the fallback names in GFAxisRegistry.](googlefonts__STAT__axisregistry.md) (`googlefonts__STAT__axisregistry`)

* [Validate defaults on fvar table match registered fallback names in GFAxisRegistry.](googlefonts__axisregistry__fvar_axis_defaults.md) (`googlefonts__axisregistry__fvar_axis_defaults`)

* [Validate foundry-defined design-variation axis tag names.](opentype__varfont__foundry_defined_tag_name.md) (`opentype__varfont__foundry_defined_tag_name`)

* [Validate size, and resolution of article images,
and ensure article page has minimum length and includes visual assets.](googlefonts__article__images.md) (`googlefonts__article__images`)

* [Validates subfamilyNameID and postScriptNameID for the default instance record](opentype__varfont__valid_default_instance_nameids.md) (`opentype__varfont__valid_default_instance_nameids`)

* [Validates that all of the instance records in a given font have distinct data](opentype__varfont__distinct_instance_records.md) (`opentype__varfont__distinct_instance_records`)

* [Validates that all of the instance records in a given font have the same size](opentype__varfont__same_size_instance_records.md) (`opentype__varfont__same_size_instance_records`)

* [Validates that all of the name IDs in an instance record are within the correct range](opentype__varfont__valid_nameids.md) (`opentype__varfont__valid_nameids`)

* [Verify that each group of fonts with the same nameID 1 has maximum of 4 fonts.](opentype__family__max_4_fonts_per_family_name.md) (`opentype__family__max_4_fonts_per_family_name`)

* [Verify that family names in the name table are consistent across all fonts in the family. Checks Typographic Family name (nameID 16) if present, otherwise uses Font Family name (nameID 1)](opentype__family__consistent_family_name.md) (`opentype__family__consistent_family_name`)

* [Version format is correct in 'name' table?](googlefonts__name__version_format.md) (`googlefonts__name__version_format`)

* [Version number has increased since previous release on Google Fonts?](googlefonts__version_bump.md) (`googlefonts__version_bump`)

* [Whitespace glyphs have ink?](whitespace_ink.md) (`whitespace_ink`)

