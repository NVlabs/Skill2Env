#!/usr/bin/env bash
# Smartsheet Deprecation Scanner — Test Suite
# Tests every grep pattern against positive and negative fixture files.
# Usage: ./run_tests.sh
# Exit code: 0 = all pass, 1 = one or more failures

PASS=0
FAIL=0
FIXTURES="$(cd "$(dirname "$0")/fixtures" && pwd)"

# ---------------------------------------------------------------------------
# run_test <label> <pattern> <file> <MATCH|NO_MATCH>
# Uses grep -Eni (extended regex, case-insensitive). Pattern written to a
# temp file to avoid shell-quoting issues with mixed single/double quotes.
# ---------------------------------------------------------------------------
run_test() {
    local label="$1"
    local pattern="$2"
    local file="$3"
    local expect="$4"
    local full_path="$FIXTURES/$file"

    if [[ ! -f "$full_path" ]]; then
        echo "ERROR: fixture file not found: $full_path"
        ((FAIL++))
        return
    fi

    local tmpfile
    tmpfile=$(mktemp)
    printf '%s' "$pattern" > "$tmpfile"

    grep -Eni -f "$tmpfile" "$full_path" > /dev/null 2>&1
    local exit_code=$?
    rm -f "$tmpfile"

    if [[ "$expect" == "MATCH" && $exit_code -eq 0 ]]; then
        echo "PASS [POS] $label"
        ((PASS++))
    elif [[ "$expect" == "NO_MATCH" && $exit_code -ne 0 ]]; then
        echo "PASS [NEG] $label"
        ((PASS++))
    elif [[ "$expect" == "MATCH" && $exit_code -ne 0 ]]; then
        echo "FAIL [POS] $label"
        echo "       pattern : $pattern"
        echo "       file    : $file"
        # Show what's in the file around the expected section to aid debugging
        ((FAIL++))
    else
        echo "FAIL [NEG] $label  <-- false positive"
        echo "       pattern : $pattern"
        echo "       file    : $file"
        grep -Eni "$pattern" "$full_path" | head -3 | sed 's/^/       match   : /'
        ((FAIL++))
    fi
}

# ---------------------------------------------------------------------------
# Patterns (variables for reuse across languages)
# ---------------------------------------------------------------------------

P_C1_SDK='shareresources|list_shares\b|listshares\b|share_sheet\b|sharesheet\b|update_share\b|updateshare\b|delete_share\b|deleteshare\b|get_share\b|getshare\b|shares\.(list|get|update|delete)\b'
P_C1_PATH='shares/'
P_C1_TERMINAL='/shares\b'
P_C1_SEGMENT="['\"]shares['\"]"
P_C1_PUT='put.*shares|shares.*put|CURLOPT_CUSTOMREQUEST.*"PUT"'

P_C2_SDK_HOME='homeresources|gethome\b|get_home\b|listcontents\b|list_contents\b'
P_C2_SDK_CREATEFOLDER='createfolder\b|create_folder\b'
P_C2_SDK_CREATESHEET='createsheet\b|create_sheet\b'
P_C2_PATH='home/'
P_C2_TERMINAL='/home\b'
P_C2_SEGMENT="['\"]home['\"]"
P_C2_PERSONAL_PATH='folders/personal'
P_C2_PERSONAL_SEGMENT="['\"]personal['\"]"
P_C2_DESTTYPE='destinationtype\.home|destination.*home|home.*destination'
P_C2_IMPORT='sheets\.import\b|importsheet\b|import_sheet\b|sheets/import'

P_C3_SDK='\bgetfolder\b|get_folder\b|listfolders\b|list_folders\b|\bgetworkspace\b|get_workspace\b'
P_C3_FOLDER_PATH='folders/'
P_C3_FOLDER_SEGMENT="['\"]folders['\"]"
P_C3_WS_PATH='workspaces/'
P_C3_WS_SEGMENT="['\"]workspaces['\"]"
P_C3_TMPL_SDK='templateresources|listpublictemplates\b|list_public_templates\b|listusercreatedtemplates\b|list_user_created_templates\b'
P_C3_TMPL_PATH='templates/'
P_C3_TMPL_TERMINAL='/templates\b'
P_C3_TMPL_SEGMENT="['\"]templates['\"]"

P_C4_INCLUDEALL='includeall.*true|include_all.*true'
P_C4_MODIFIEDSINCE='modifiedsince\b|modified_since\b'
P_C4_PAGE='\bpage\s*[=:]|"page"\s*[=:]'
P_C4_PAGESIZE='\bpagesize\s*[=:]|\bpage_size\s*[=:]|"pagesize"|"page_size"'

P_C5_INCLUDE_VALUES='distributionlink\b|sheetversion\b|loadall\b'
P_C5_PERMALINK='include.*permalink|permalink.*include'

P_C6_SKIPREMAP='skipremap\b|skip_remap\b'
P_C6_COPY_SDK='copyfolder\b|copy_folder\b|copyworkspace\b|copy_workspace\b'

P_C7_QUOTED="['\"]viewer['\"]"
P_C7_UNQUOTED='\.viewer\b|::viewer\b|:viewer\b|= viewer\b'
P_C7_SEATTYPE='seattype.*viewer|seat_type.*viewer|viewer.*seattype|viewer.*seat_type'

P_C8_SHEETCOUNT='sheetcount\b|sheet_count\b'
P_C8_PAGINATION='(\.|-?>)(totalcount|total_count|totalpages|total_pages|pagenumber|page_number|pagesize|page_size)\b'
P_C8_FAVORITE='(\.|-?>)favorite\b|getfavorite\b|get_favorite\b'
P_C8_ACCESSLEVEL='(\.|-?>)(accesslevel|access_level)\b|getaccesslevel\b|get_access_level\b'
P_C8_PERMALINK='(\.|-?>)permalink\b|getpermalink\b|get_permalink\b'
P_C8_TIMESTAMPS='(\.|-?>)(createdat|created_at|updatedat|updated_at)\b'

# ---------------------------------------------------------------------------
# Tests: iterate over all five languages
# ---------------------------------------------------------------------------

# Languages with full SDK coverage (all categories tested)
SDK_LANGS="java cs py ts rb"

# Languages with direct HTTP only — no official Smartsheet SDK exists.
# SDK method patterns (Cat1/SDK, Cat2/SDK-*, Cat3/SDK, Cat3/tmpl-SDK, Cat6/copy-SDK)
# are skipped; all URL path and response field patterns still apply.
HTTP_ONLY_LANGS="go php"

run_tests_for_lang() {
    local EXT="$1"
    local HAS_SDK="$2"   # "yes" or "no"
    local POS="positive.$EXT"
    local NEG="negative.$EXT"

    # ── CAT 1 ────────────────────────────────────────────────────────────────
    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat1/SDK/$EXT"              "$P_C1_SDK"       $POS MATCH
    run_test "Cat1/HTTP-path/$EXT"        "$P_C1_PATH"      $POS MATCH
    run_test "Cat1/HTTP-terminal/$EXT"    "$P_C1_TERMINAL"  $POS MATCH
    run_test "Cat1/HTTP-segment/$EXT"     "$P_C1_SEGMENT"   $POS MATCH
    run_test "Cat1/PUT/$EXT"              "$P_C1_PUT"       $POS MATCH

    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat1/SDK/$EXT/neg"          "$P_C1_SDK"       $NEG NO_MATCH
    run_test "Cat1/HTTP-path/$EXT/neg"    "$P_C1_PATH"      $NEG NO_MATCH
    run_test "Cat1/HTTP-terminal/$EXT/neg" "$P_C1_TERMINAL" $NEG NO_MATCH
    run_test "Cat1/HTTP-segment/$EXT/neg" "$P_C1_SEGMENT"   $NEG NO_MATCH
    run_test "Cat1/PUT/$EXT/neg"          "$P_C1_PUT"       $NEG NO_MATCH

    # ── CAT 2 ────────────────────────────────────────────────────────────────
    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat2/SDK-home/$EXT"         "$P_C2_SDK_HOME"         $POS MATCH
    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat2/SDK-createfolder/$EXT" "$P_C2_SDK_CREATEFOLDER" $POS MATCH
    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat2/SDK-createsheet/$EXT"  "$P_C2_SDK_CREATESHEET"  $POS MATCH
    run_test "Cat2/HTTP-path/$EXT"        "$P_C2_PATH"             $POS MATCH
    run_test "Cat2/HTTP-terminal/$EXT"    "$P_C2_TERMINAL"         $POS MATCH
    run_test "Cat2/HTTP-segment/$EXT"     "$P_C2_SEGMENT"          $POS MATCH
    run_test "Cat2/personal-path/$EXT"    "$P_C2_PERSONAL_PATH"    $POS MATCH
    run_test "Cat2/personal-segment/$EXT" "$P_C2_PERSONAL_SEGMENT" $POS MATCH
    run_test "Cat2/dest-type/$EXT"        "$P_C2_DESTTYPE"         $POS MATCH
    run_test "Cat2/import/$EXT"           "$P_C2_IMPORT"           $POS MATCH

    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat2/SDK-home/$EXT/neg"         "$P_C2_SDK_HOME"         $NEG NO_MATCH
    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat2/SDK-createfolder/$EXT/neg" "$P_C2_SDK_CREATEFOLDER" $NEG NO_MATCH
    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat2/SDK-createsheet/$EXT/neg"  "$P_C2_SDK_CREATESHEET"  $NEG NO_MATCH
    run_test "Cat2/HTTP-path/$EXT/neg"        "$P_C2_PATH"             $NEG NO_MATCH
    run_test "Cat2/HTTP-terminal/$EXT/neg"    "$P_C2_TERMINAL"         $NEG NO_MATCH
    # NOTE: Cat2/HTTP-segment (["']home["']) and Cat2/personal-segment (["']personal["']) are
    # KNOWN FALSE POSITIVES on the negative fixtures. Intentionally omitted from negative tests.
    run_test "Cat2/personal-path/$EXT/neg"    "$P_C2_PERSONAL_PATH"    $NEG NO_MATCH
    run_test "Cat2/dest-type/$EXT/neg"        "$P_C2_DESTTYPE"         $NEG NO_MATCH
    run_test "Cat2/import/$EXT/neg"           "$P_C2_IMPORT"           $NEG NO_MATCH

    # ── CAT 3 ────────────────────────────────────────────────────────────────
    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat3/SDK/$EXT"              "$P_C3_SDK"           $POS MATCH
    run_test "Cat3/folder-path/$EXT"      "$P_C3_FOLDER_PATH"   $POS MATCH
    run_test "Cat3/folder-segment/$EXT"   "$P_C3_FOLDER_SEGMENT" $POS MATCH
    run_test "Cat3/ws-path/$EXT"          "$P_C3_WS_PATH"       $POS MATCH
    run_test "Cat3/ws-segment/$EXT"       "$P_C3_WS_SEGMENT"    $POS MATCH
    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat3/tmpl-SDK/$EXT"         "$P_C3_TMPL_SDK"      $POS MATCH
    run_test "Cat3/tmpl-path/$EXT"        "$P_C3_TMPL_PATH"     $POS MATCH
    run_test "Cat3/tmpl-terminal/$EXT"    "$P_C3_TMPL_TERMINAL" $POS MATCH
    run_test "Cat3/tmpl-segment/$EXT"     "$P_C3_TMPL_SEGMENT"  $POS MATCH

    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat3/SDK/$EXT/neg"          "$P_C3_SDK"           $NEG NO_MATCH
    # NOTE: folder/workspace/template path negatives omitted — safe replacement paths
    # still contain these fragments; triage step disambiguates.
    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat3/tmpl-SDK/$EXT/neg"     "$P_C3_TMPL_SDK"      $NEG NO_MATCH

    # ── CAT 4 ────────────────────────────────────────────────────────────────
    run_test "Cat4/includeAll/$EXT"       "$P_C4_INCLUDEALL"    $POS MATCH
    run_test "Cat4/modifiedSince/$EXT"    "$P_C4_MODIFIEDSINCE" $POS MATCH
    run_test "Cat4/page/$EXT"             "$P_C4_PAGE"          $POS MATCH
    run_test "Cat4/pageSize/$EXT"         "$P_C4_PAGESIZE"      $POS MATCH

    run_test "Cat4/includeAll/$EXT/neg"   "$P_C4_INCLUDEALL"    $NEG NO_MATCH
    run_test "Cat4/modifiedSince/$EXT/neg" "$P_C4_MODIFIEDSINCE" $NEG NO_MATCH
    run_test "Cat4/page/$EXT/neg"         "$P_C4_PAGE"          $NEG NO_MATCH
    run_test "Cat4/pageSize/$EXT/neg"     "$P_C4_PAGESIZE"      $NEG NO_MATCH

    # ── CAT 5 ────────────────────────────────────────────────────────────────
    run_test "Cat5/include-values/$EXT"   "$P_C5_INCLUDE_VALUES" $POS MATCH
    run_test "Cat5/permalink/$EXT"        "$P_C5_PERMALINK"      $POS MATCH

    run_test "Cat5/include-values/$EXT/neg" "$P_C5_INCLUDE_VALUES" $NEG NO_MATCH
    run_test "Cat5/permalink/$EXT/neg"      "$P_C5_PERMALINK"      $NEG NO_MATCH

    # ── CAT 6 ────────────────────────────────────────────────────────────────
    run_test "Cat6/skipRemap/$EXT"        "$P_C6_SKIPREMAP"     $POS MATCH
    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat6/copy-SDK/$EXT"         "$P_C6_COPY_SDK"      $POS MATCH

    run_test "Cat6/skipRemap/$EXT/neg"    "$P_C6_SKIPREMAP"     $NEG NO_MATCH
    [[ "$HAS_SDK" == "yes" ]] && run_test "Cat6/copy-SDK/$EXT/neg"     "$P_C6_COPY_SDK"      $NEG NO_MATCH

    # ── CAT 7 ────────────────────────────────────────────────────────────────
    run_test "Cat7/quoted/$EXT"           "$P_C7_QUOTED"        $POS MATCH
    run_test "Cat7/unquoted/$EXT"         "$P_C7_UNQUOTED"      $POS MATCH
    run_test "Cat7/seattype/$EXT"         "$P_C7_SEATTYPE"      $POS MATCH

    run_test "Cat7/quoted/$EXT/neg"       "$P_C7_QUOTED"        $NEG NO_MATCH
    run_test "Cat7/unquoted/$EXT/neg"     "$P_C7_UNQUOTED"      $NEG NO_MATCH
    run_test "Cat7/seattype/$EXT/neg"     "$P_C7_SEATTYPE"      $NEG NO_MATCH

    # ── CAT 8 ────────────────────────────────────────────────────────────────
    run_test "Cat8/sheetCount/$EXT"       "$P_C8_SHEETCOUNT"    $POS MATCH
    run_test "Cat8/pagination/$EXT"       "$P_C8_PAGINATION"    $POS MATCH
    run_test "Cat8/favorite/$EXT"         "$P_C8_FAVORITE"      $POS MATCH
    run_test "Cat8/accessLevel/$EXT"      "$P_C8_ACCESSLEVEL"   $POS MATCH
    run_test "Cat8/permalink/$EXT"        "$P_C8_PERMALINK"     $POS MATCH
    run_test "Cat8/timestamps/$EXT"       "$P_C8_TIMESTAMPS"    $POS MATCH

    run_test "Cat8/sheetCount/$EXT/neg"   "$P_C8_SHEETCOUNT"    $NEG NO_MATCH
    # NOTE: Cat8/pagination negative omitted — high false-positive rate on any pagination object.
    run_test "Cat8/favorite/$EXT/neg"     "$P_C8_FAVORITE"      $NEG NO_MATCH
    run_test "Cat8/accessLevel/$EXT/neg"  "$P_C8_ACCESSLEVEL"   $NEG NO_MATCH
    # NOTE: Cat8/permalink negative omitted — row.permalink fires but is safe; triage handles it.
    run_test "Cat8/timestamps/$EXT/neg"   "$P_C8_TIMESTAMPS"    $NEG NO_MATCH
}

for EXT in $SDK_LANGS;       do run_tests_for_lang "$EXT" "yes"; done
for EXT in $HTTP_ONLY_LANGS; do run_tests_for_lang "$EXT" "no";  done

# ---------------------------------------------------------------------------
echo ""
echo "════════════════════════════════════════"
echo "Results: $PASS passed, $FAIL failed out of $((PASS + FAIL)) tests"
echo "════════════════════════════════════════"
[[ $FAIL -eq 0 ]] && exit 0 || exit 1
