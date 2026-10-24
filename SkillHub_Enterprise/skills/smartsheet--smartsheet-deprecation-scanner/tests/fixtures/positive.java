// CAT1: Sharing — SDK methods
smartsheet.sheetResources().shareResources().listShares(sheetId, null, null);
smartsheet.reportResources().shareResources().getShare(reportId, shareId);
smartsheet.sightResources().shareResources().updateShare(sightId, share);
smartsheet.workspaceResources().shareResources().deleteShare(wsId, shareId);
// CAT1: Sharing — direct HTTP path variants
String url1 = baseUrl + "/sheets/" + id + "/shares/";
String url2 = baseUrl + "/sheets/" + id + "/shares/" + shareId;
String url3 = baseUrl + "/workspaces/" + id + "/shares";
// CAT1: Sharing — standalone segment
String seg = "shares";
// CAT1: Sharing — PUT method + shares (⚠ HTTP METHOD CHANGE)
restTemplate.put(baseUrl + "/sheets/" + id + "/shares/" + shareId, body);

// CAT2: Home / Sheets folder — SDK methods
smartsheet.homeResources().listFolders(null);
smartsheet.homeResources().getHome(null);
smartsheet.homeResources().folderResources().createFolder(folder);
smartsheet.sheets.createSheet(sheet);
// CAT2: Home / Sheets folder — direct HTTP
String homeUrl = baseUrl + "/home/folders";
String homeUrl2 = baseUrl + "/home";
String homeSeg = "home";
String personalUrl = baseUrl + "/folders/personal";
String personalSeg = "personal";
// CAT2: Destination type home
DestinationType dt = DestinationType.HOME;
String destBody = "{\"destination\": \"home\"}";
// CAT2: Import
restTemplate.postForEntity(baseUrl + "/sheets/import", body, String.class);

// CAT3: Folder & workspace navigation — SDK methods
smartsheet.folderResources().getFolder(folderId, null);
smartsheet.folderResources().listFolders(folderId, null, null);
smartsheet.workspaceResources().getWorkspace(wsId, null);
smartsheet.workspaceResources().listFolders(wsId, null, null);
smartsheet.templateResources().listPublicTemplates();
smartsheet.templateResources().listUserCreatedTemplates();
// CAT3: Folder & workspace navigation — direct HTTP
String folderUrl = baseUrl + "/folders/" + folderId;
String folderSeg = "folders";
String wsUrl = baseUrl + "/workspaces/" + wsId;
String wsSeg = "workspaces";
String tmplUrl = baseUrl + "/templates/public";
String tmplTerminal = baseUrl + "/templates";
String tmplSeg = "templates";

// CAT4: Pagination params
params.put("includeAll", true);
params.put("include_all", true);
params.put("modifiedSince", since);
params.put("modified_since", since);
params.put("page", 2);
int page = 2;
params.put("pageSize", 100);
params.put("page_size", 100);

// CAT5: Deprecated include= values
params.put("include", "distributionLink");
params.put("include", "sheetVersion");
params.put("include", "loadAll");
params.put("include", "permalink");
String query = "include=permalink";

// CAT6: Copy params (BROKEN since 2026-03-09)
params.put("skipRemap", true);
params.put("skip_remap", true);
smartsheet.folderResources().copyFolder(folderId, destination);
smartsheet.workspaceResources().copyWorkspace(wsId, destination);

// CAT7: VIEWER seat type
String seat1 = "VIEWER";
SeatType st = SeatType.VIEWER;
params.put("seatType", "VIEWER");
params.put("seat_type", "viewer");

// CAT8: Deprecated response fields
int sc = user.sheetCount;
int sc2 = user.getSheetCount();
int tc = result.totalCount;
int tp = result.totalPages;
int pn = result.pageNumber;
int ps = result.pageSize;
boolean fav = sight.favorite;
boolean fav2 = sight.getFavorite();
String al = workspace.accessLevel;
String al2 = workspace.getAccessLevel();
String pl = workspace.permalink;
String pl2 = workspace.getPermalink();
String ca = share.createdAt;
String ua = share.updatedAt;
