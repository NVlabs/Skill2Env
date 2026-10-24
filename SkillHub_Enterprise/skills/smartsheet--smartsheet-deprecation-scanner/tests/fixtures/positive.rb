# CAT1: Sharing — SDK methods (Ruby: shares.list/get/update/delete; other SDKs: listShares etc)
result = client.sheets.shares.list(sheet_id)
result = client.reports.shares.list(report_id)
share = client.sights.shares.get(sight_id, share_id)
client.workspaces.shares.update(ws_id, share_id, share_body)
client.sheets.shares.delete(sheet_id, share_id)
result = client.sheets.listShares(sheet_id)
client.sheets.deleteShare(sheet_id, share_id)
# CAT1: Sharing — direct HTTP path variants
url1 = "#{base}/sheets/#{sheet_id}/shares/"
url2 = "#{base}/sheets/#{sheet_id}/shares/#{share_id}"
url3 = base + '/sheets/' + sheet_id.to_s + '/shares/' + share_id.to_s
# CAT1: Sharing — standalone segment (both quote styles)
seg1 = "shares"
seg2 = 'shares'
# CAT1: Sharing — PUT + shares (⚠ HTTP METHOD CHANGE)
HTTParty.put("#{base}/sheets/#{sheet_id}/shares/#{share_id}", body: body)

# CAT2: Home / Sheets folder — SDK methods
result = client.home.folders.list
result = client.home.list_contents
client.home.folders.create(folder_body)
client.home.create_folder(folder_body)
client.sheets.create_sheet(sheet_body)
# CAT2: Home / Sheets folder — direct HTTP
url4 = "#{base}/home/folders"
url5 = "#{base}/home"
seg3 = "home"
seg4 = 'home'
url6 = "#{base}/folders/personal"
seg5 = "personal"
seg6 = 'personal'
# CAT2: Destination type home
body1 = { destinationType: 'home' }
body2 = { destination: 'home' }
# CAT2: Import
client.sheets.import_sheet(file, import_type)
url7 = "#{base}/sheets/import"

# CAT3: Folder & workspace navigation — SDK methods
folder = client.folders.get(folder_id)
folders = client.folders.list(folder_id)
ws = client.workspaces.get(workspace_id)
ws_folders = client.workspaces.list_folders(workspace_id)
client.templates.list_public_templates
client.templates.list_user_created_templates
# CAT3: Folder & workspace navigation — direct HTTP
url8 = "#{base}/folders/#{folder_id}"
seg7 = "folders"
seg8 = 'folders'
url9 = "#{base}/workspaces/#{workspace_id}"
seg9 = "workspaces"
seg10 = 'workspaces'
url10 = "#{base}/templates/public"
url11 = "#{base}/templates"
seg11 = "templates"
seg12 = 'templates'

# CAT4: Pagination params
params = { includeAll: true }
params2 = { include_all: true }
params3 = { modifiedSince: since }
params4 = { modified_since: since }
params5 = { page: 2 }
params6 = { pageSize: 100 }
params7 = { page_size: 100 }

# CAT5: Deprecated include= values
params8 = { include: 'distributionLink' }
params9 = { include: 'sheetVersion' }
params10 = { include: 'loadAll' }
params11 = { include: 'permalink' }

# CAT6: Copy params (BROKEN since 2026-03-09)
params12 = { skipRemap: true }
params13 = { skip_remap: true }
client.folders.copy_folder(folder_id, destination)
client.workspaces.copy_workspace(workspace_id, destination)

# CAT7: VIEWER seat type — quoted strings
seat1 = "VIEWER"
seat2 = 'VIEWER'
# CAT7: VIEWER seat type — Ruby symbol and unquoted enum
seat3 = :VIEWER
seat4 = SeatType::VIEWER
params14 = { seatType: 'VIEWER' }
params15 = { seat_type: :viewer }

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
