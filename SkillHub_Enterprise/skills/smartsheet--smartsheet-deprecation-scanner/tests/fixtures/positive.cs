// CAT1: Sharing — SDK methods
PaginatedResult<Share> s1 = smartsheet.SheetResources.ShareResources.ListShares(sheetId);
Share s2 = smartsheet.ReportResources.ShareResources.GetShare(reportId, shareId);
smartsheet.SightResources.ShareResources.UpdateShare(sightId, share);
smartsheet.WorkspaceResources.ShareResources.DeleteShare(wsId, shareId);
// CAT1: Sharing — direct HTTP path variants
string url1 = $"{base}/sheets/{id}/shares/";
string url2 = $"{base}/sheets/{id}/shares/{shareId}";
string url3 = base + "/sheets/" + id + "/shares/" + shareId;
// CAT1: Sharing — standalone segment (both quote styles)
string seg1 = "shares";
string seg2 = 'shares';
// CAT1: Sharing — PUT + shares (⚠ HTTP METHOD CHANGE)
await client.PutAsync($"{base}/sheets/{id}/shares/{shareId}", content);

// CAT2: Home / Sheets folder — SDK methods
smartsheet.HomeResources.ListFolders(null);
smartsheet.HomeResources.GetHome(null);
smartsheet.HomeResources.FolderResources.CreateFolder(folder);
smartsheet.SheetResources.CreateSheet(sheet);
// CAT2: Home / Sheets folder — direct HTTP
string homeUrl = $"{base}/home/folders";
string homeTerminal = $"{base}/home";
string homeSeg1 = "home";
string homeSeg2 = 'home';
string personalUrl = $"{base}/folders/personal";
string personalSeg1 = "personal";
string personalSeg2 = 'personal';
// CAT2: Destination type home
DestinationType dt = DestinationType.HOME;
string destBody = "{\"destination\": \"home\"}";
// CAT2: Import
smartsheet.SheetResources.ImportSheet(file, importType, themeId);
string importUrl = $"{base}/sheets/import";

// CAT3: Folder & workspace navigation — SDK methods
smartsheet.FolderResources.GetFolder(folderId, null);
smartsheet.FolderResources.ListFolders(folderId, null);
smartsheet.WorkspaceResources.GetWorkspace(wsId, null);
smartsheet.WorkspaceResources.ListFolders(wsId, null);
smartsheet.TemplateResources.ListPublicTemplates();
smartsheet.TemplateResources.ListUserCreatedTemplates();
// CAT3: Folder & workspace navigation — direct HTTP
string folderUrl = $"{base}/folders/{folderId}";
string folderSeg1 = "folders";
string folderSeg2 = 'folders';
string wsUrl = $"{base}/workspaces/{wsId}";
string wsSeg1 = "workspaces";
string wsSeg2 = 'workspaces';
string tmplUrl = $"{base}/templates/public";
string tmplTerminal = $"{base}/templates";
string tmplSeg1 = "templates";
string tmplSeg2 = 'templates';

// CAT4: Pagination params
var pag = new PaginationParameters { IncludeAll = true };
var r1 = new { includeAll = true };
var r2 = new { include_all = true };
var r3 = new { modifiedSince = since };
var r4 = new { modified_since = since };
var r5 = new { page = 2 };
int page = 2;
var r6 = new { pageSize = 100 };
var r7 = new { page_size = 100 };

// CAT5: Deprecated include= values
string inc1 = "distributionLink";
string inc2 = "sheetVersion";
string inc3 = "loadAll";
string inc4 = "include=permalink";

// CAT6: Copy params (BROKEN since 2026-03-09)
var copy1 = new { skipRemap = true };
var copy2 = new { skip_remap = true };
smartsheet.FolderResources.CopyFolder(folderId, dest, null, null);
smartsheet.WorkspaceResources.CopyWorkspace(wsId, dest, null, null);

// CAT7: VIEWER seat type
string seat1 = "VIEWER";
SeatType st = SeatType.VIEWER;
var filter1 = new { seatType = "VIEWER" };
var filter2 = new { seat_type = "viewer" };

// CAT8: Deprecated response fields
int sc = user.SheetCount;
int tc = response.TotalCount;
int tp = response.TotalPages;
int pn = response.PageNumber;
int ps = response.PageSize;
bool fav = sight.Favorite;
string al = workspace.AccessLevel;
string pl = workspace.Permalink;
string ca = share.CreatedAt;
string ua = share.UpdatedAt;
