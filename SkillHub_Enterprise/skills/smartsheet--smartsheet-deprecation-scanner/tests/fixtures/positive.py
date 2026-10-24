# CAT1: Sharing — SDK methods
result = smartsheet_client.Sheets.list_shares(sheet_id)
result = smartsheet_client.Reports.list_shares(report_id)
result = smartsheet_client.Sights.get_share(sight_id, share_id)
smartsheet_client.Workspaces.update_share(ws_id, share_id, share)
smartsheet_client.Sheets.delete_share(sheet_id, share_id)
smartsheet_client.Sheets.share_sheet(sheet_id, share_list, send_email=True)
# CAT1: Sharing — direct HTTP path variants
url1 = f"{base}/sheets/{sheet_id}/shares/"
url2 = base + "/sheets/" + str(sheet_id) + "/shares/" + str(share_id)
# CAT1: Sharing — standalone segment (both quote styles)
seg1 = "shares"
seg2 = 'shares'
# CAT1: Sharing — PUT + shares (⚠ HTTP METHOD CHANGE)
requests.put(f"{base}/sheets/{sheet_id}/shares/{share_id}", json=body, headers=hdrs)

# CAT2: Home / Sheets folder — SDK methods
smartsheet_client.Home.list_contents()
smartsheet_client.Home.list_folders()
smartsheet_client.Home.create_folder(folder)
smartsheet_client.Sheets.create_sheet(sheet)
# CAT2: Home / Sheets folder — direct HTTP
url3 = f"{base}/home/folders"
url4 = f"{base}/home"
seg3 = "home"
seg4 = 'home'
url5 = f"{base}/folders/personal"
seg5 = "personal"
seg6 = 'personal'
# CAT2: Destination type home
body1 = {"destinationType": "home"}
body2 = {"destination": "home"}
# CAT2: Import
smartsheet_client.Sheets.import_sheet(file, import_type, theme_id)
url6 = f"{base}/sheets/import"

# CAT3: Folder & workspace navigation — SDK methods
smartsheet_client.Folders.get_folder(folder_id)
smartsheet_client.Folders.list_folders(folder_id)
smartsheet_client.Workspaces.get_workspace(workspace_id)
smartsheet_client.Workspaces.list_folders(workspace_id)
smartsheet_client.Templates.list_public_templates()
smartsheet_client.Templates.list_user_created_templates()
# CAT3: Folder & workspace navigation — direct HTTP
url7 = f"{base}/folders/{folder_id}"
seg7 = "folders"
seg8 = 'folders'
url8 = f"{base}/workspaces/{workspace_id}"
seg9 = "workspaces"
seg10 = 'workspaces'
url9 = f"{base}/templates/public"
url10 = f"{base}/templates"
seg11 = "templates"
seg12 = 'templates'

# CAT4: Pagination params
params = {"includeAll": True}
params2 = {"include_all": True}
params3 = {"modifiedSince": since}
params4 = {"modified_since": since}
params5 = {"page": 2}
params6 = {"pageSize": 100}
params7 = {"page_size": 100}
smartsheet_client.Sights.list_sights(include_all=True)

# CAT5: Deprecated include= values
params8 = {"include": "distributionLink"}
params9 = {"include": "sheetVersion"}
params10 = {"include": "loadAll"}
params11 = {"include": "permalink"}

# CAT6: Copy params (BROKEN since 2026-03-09)
params12 = {"skipRemap": True}
params13 = {"skip_remap": True}
smartsheet_client.Folders.copy_folder(folder_id, destination)
smartsheet_client.Workspaces.copy_workspace(workspace_id, destination)

# CAT7: VIEWER seat type
seat1 = "VIEWER"
seat2 = 'VIEWER'
params14 = {"seatType": "VIEWER"}
params15 = {"seat_type": "viewer"}
seat_type = VIEWER

# CAT8: Deprecated response fields
sc = user.sheet_count
tc = result.total_count
tp = result.total_pages
pn = result.page_number
ps = result.page_size
fav = sight.favorite
al = workspace.access_level
pl = workspace.permalink
ca = share.created_at
ua = share.updated_at
