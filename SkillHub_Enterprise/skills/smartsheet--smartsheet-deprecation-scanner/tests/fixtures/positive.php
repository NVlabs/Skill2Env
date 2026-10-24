<?php
// CAT1: Sharing — direct HTTP (no official PHP SDK)
$url1 = $baseUrl . "/sheets/" . $sheetId . "/shares/";
$url2 = "{$baseUrl}/sheets/{$sheetId}/shares/{$shareId}";
$seg1 = "shares";
$seg2 = 'shares';
$ch = curl_init($baseUrl . "/sheets/" . $sheetId . "/shares/" . $shareId);
curl_setopt($ch, CURLOPT_CUSTOMREQUEST, "PUT");

// CAT2: Home / Sheets folder — direct HTTP
$url3 = $baseUrl . "/home/folders";
$url4 = $baseUrl . "/home";
$seg3 = "home";
$seg4 = 'home';
$url5 = $baseUrl . "/folders/personal";
$seg5 = "personal";
$seg6 = 'personal';
$body1 = ["destination" => "home"];
$body2 = ["destinationType" => "home"];
$url6 = $baseUrl . "/sheets/import";

// CAT3: Folder & workspace navigation — direct HTTP
$url7 = $baseUrl . "/folders/" . $folderId;
$seg7 = "folders";
$seg8 = 'folders';
$url8 = $baseUrl . "/workspaces/" . $wsId;
$seg9 = "workspaces";
$seg10 = 'workspaces';
$url9 = $baseUrl . "/templates/public";
$url10 = $baseUrl . "/templates";
$seg11 = "templates";
$seg12 = 'templates';

// CAT4: Pagination params
$params1 = ["includeAll" => true];
$params2 = ["include_all" => true];
$params3 = ["modifiedSince" => $since];
$params4 = ["modified_since" => $since];
$params5 = ["page" => 2];
$params6 = ["pageSize" => 100];
$params7 = ["page_size" => 100];

// CAT5: Deprecated include= values
$params8 = ["include" => "distributionLink"];
$params9 = ["include" => "sheetVersion"];
$params10 = ["include" => "loadAll"];
$params11 = ["include" => "permalink"];

// CAT6: Copy params (BROKEN since 2026-03-09)
$params12 = ["skipRemap" => true];
$params13 = ["skip_remap" => true];

// CAT7: VIEWER seat type
$seat1 = "VIEWER";
$seat2 = 'VIEWER';
$params14 = ["seatType" => "VIEWER"];
$params15 = ["seat_type" => "viewer"];
$seatType = VIEWER;

// CAT8: Deprecated response fields
$sc = $user->sheet_count;
$tc = $result->total_count;
$tp = $result->total_pages;
$pn = $result->page_number;
$ps = $result->page_size;
$fav = $sight->favorite;
$al = $workspace->access_level;
$pl = $workspace->permalink;
$ca = $share->created_at;
$ua = $share->updated_at;
