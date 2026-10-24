<?php
// CAT1 negatives
$shareholders = $company->getShareholders();
$sharePointUrl = "https://myco.sharepoint.com";
$isShareable = $resource->isShareable();

// CAT2 negatives: "home" and "personal" not in API URL context
$homeDir = $_SERVER['HOME'];
$homepage = "https://example.com/homepage";
$personalData = $record->personal_data;
$destination = "workspace";
// Safe replacement paths
$safe1 = $baseUrl . "/folders/" . $folderId . "/children";
$safe2 = $baseUrl . "/folders/" . $folderId . "/metadata";
$safe3 = $baseUrl . "/workspaces/" . $wsId . "/children";

// CAT3 negatives: local template path
$localTemplate = "templates/email_template.html";

// CAT4 negatives: "page" not at param-assignment boundary
$pageTitle = "My Report";
$hasNextPage = $cursor->hasNextPage();
$pdfPage = $document->getPage(3);

// CAT6 negatives: filesystem copy
copy($srcFile, $dstFile);

// CAT7 negatives: viewer without quotes or seat-type context
$isViewerMode = $config->isViewerMode;
$viewerCount = $session->viewerCount;

// CAT8 negatives: fields set in array literal (no arrow accessor on left side)
$fields = [
    "created_at" => date("Y-m-d"),
    "updated_at" => date("Y-m-d"),
    "total_count" => 0,
    "results_per_page" => 25,
];
