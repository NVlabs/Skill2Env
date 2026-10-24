// CAT1: Sharing — SDK methods
const s1 = await client.sheets.listShares(sheetId);
const s2 = await client.reports.listShares(reportId);
const s3 = await client.sights.getShare(sightId, shareId);
await client.workspaces.updateShare(wsId, shareId, shareBody);
await client.sheets.deleteShare(sheetId, shareId);
await client.sheets.share(sheetId, shareBody, sendEmail);
// CAT1: Sharing — direct HTTP path variants
const r1 = await axios.get(`${base}/sheets/${sheetId}/shares/`);
const r2 = await axios.get(`${base}/sheets/${sheetId}/shares/${shareId}`);
const r3 = await axios.get(base + '/sheets/' + sheetId + '/shares/' + shareId);
// CAT1: Sharing — standalone segment (both quote styles)
const seg1 = "shares";
const seg2 = 'shares';
// CAT1: Sharing — PUT + shares (⚠ HTTP METHOD CHANGE)
await axios.put(`${base}/sheets/${sheetId}/shares/${shareId}`, body, cfg);

// CAT2: Home / Sheets folder — SDK methods
const h1 = await client.home.listContents();
const h2 = await client.home.listFolders();
await client.home.createFolder(folderBody);
await client.sheets.createSheet(sheetBody);
// CAT2: Home / Sheets folder — direct HTTP
const r4 = await axios.get(`${base}/home/folders`);
const r5 = await axios.get(`${base}/home`);
const seg3 = "home";
const seg4 = 'home';
const r6 = await axios.get(`${base}/folders/personal`);
const seg5 = "personal";
const seg6 = 'personal';
// CAT2: Destination type home
const body1 = { destinationType: 'home' };
const body2 = { destination: 'home' };
// CAT2: Import
await client.sheets.importSheet(file, 'xlsx', opts);
const r7 = await axios.post(`${base}/sheets/import`, formData, cfg);

// CAT3: Folder & workspace navigation — SDK methods
const f1 = await client.folders.getFolder(folderId);
const f2 = await client.folders.listFolders(folderId);
const w1 = await client.workspaces.getWorkspace(wsId);
const w2 = await client.workspaces.listFolders(wsId);
await client.templates.listPublicTemplates();
await client.templates.listUserCreatedTemplates();
// CAT3: Folder & workspace navigation — direct HTTP
const r8 = await axios.get(`${base}/folders/${folderId}`);
const seg7 = "folders";
const seg8 = 'folders';
const r9 = await axios.get(`${base}/workspaces/${wsId}`);
const seg9 = "workspaces";
const seg10 = 'workspaces';
const r10 = await axios.get(`${base}/templates/public`);
const r11 = await axios.get(`${base}/templates`);
const seg11 = "templates";
const seg12 = 'templates';

// CAT4: Pagination params
const p1 = await client.workspaces.listWorkspaces({ includeAll: true });
const p2 = { include_all: true };
const p3 = { modifiedSince: since };
const p4 = { modified_since: since };
const p5 = { page: 2 };
const p6 = { pageSize: 100 };
const p7 = { page_size: 100 };

// CAT5: Deprecated include= values
const i1 = { include: 'distributionLink' };
const i2 = { include: 'sheetVersion' };
const i3 = { include: 'loadAll' };
const i4 = { include: 'permalink' };

// CAT6: Copy params (BROKEN since 2026-03-09)
const c1 = { skipRemap: true };
const c2 = { skip_remap: true };
await client.folders.copyFolder(folderId, destBody);
await client.workspaces.copyWorkspace(wsId, destBody);

// CAT7: VIEWER seat type
const seat1 = "VIEWER";
const seat2 = 'VIEWER';
const filter1 = { seatType: 'VIEWER' };
const filter2 = SeatType.VIEWER;
const filter3 = { seat_type: 'viewer' };

// CAT8: Deprecated response fields
const sc = user.sheetCount;
const tc = result.totalCount;
const tp = result.totalPages;
const pn = result.pageNumber;
const ps = result.pageSize;
const fav = sight.favorite;
const al = workspace.accessLevel;
const pl = workspace.permalink;
const ca = share.createdAt;
const ua = share.updatedAt;
