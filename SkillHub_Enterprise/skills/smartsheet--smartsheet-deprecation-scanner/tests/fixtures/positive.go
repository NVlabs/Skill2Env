// CAT1: Sharing — direct HTTP (no official Go SDK; all usage is direct HTTP)
url1 := baseURL + "/sheets/" + sheetID + "/shares/"
url2 := fmt.Sprintf("%s/sheets/%s/shares/%s", baseURL, sheetID, shareID)
seg1 := "shares"
req, _ := http.NewRequest("PUT", baseURL+"/sheets/"+sheetID+"/shares/"+shareID, body)

// CAT2: Home / Sheets folder — direct HTTP
url3 := baseURL + "/home/folders"
url4 := baseURL + "/home"
seg2 := "home"
url5 := baseURL + "/folders/personal"
seg3 := "personal"
bodyMap := map[string]string{"destination": "home"}
url6 := baseURL + "/sheets/import"

// CAT3: Folder & workspace navigation — direct HTTP
url7 := fmt.Sprintf("%s/folders/%s", baseURL, folderID)
seg4 := "folders"
url8 := fmt.Sprintf("%s/workspaces/%s", baseURL, wsID)
seg5 := "workspaces"
url9 := baseURL + "/templates/public"
url10 := baseURL + "/templates"
seg6 := "templates"

// CAT4: Pagination params
params := map[string]interface{}{"includeAll": true}
params2 := map[string]interface{}{"include_all": true}
params3 := map[string]interface{}{"modifiedSince": since}
params4 := map[string]interface{}{"modified_since": since}
params5 := map[string]interface{}{"page": 2}
params6 := map[string]interface{}{"pageSize": 100}
params7 := map[string]string{"page_size": "100"}
q := url.Values{}
q.Set("pageSize", "100")

// CAT5: Deprecated include= values
params8 := map[string]string{"include": "distributionLink"}
params9 := map[string]string{"include": "sheetVersion"}
params10 := map[string]string{"include": "loadAll"}
params11 := map[string]string{"include": "permalink"}

// CAT6: Copy params (BROKEN since 2026-03-09)
params12 := map[string]interface{}{"skipRemap": true}
params13 := map[string]interface{}{"skip_remap": true}

// CAT7: VIEWER seat type
seat1 := "VIEWER"
params14 := map[string]string{"seatType": "VIEWER"}
params15 := map[string]string{"seat_type": "viewer"}
seatType = VIEWER

// CAT8: Deprecated response fields
_ = response.SheetCount
_ = result.TotalCount
_ = result.TotalPages
_ = result.PageNumber
_ = result.PageSize
_ = sight.Favorite
_ = workspace.AccessLevel
_ = workspace.Permalink
_ = share.CreatedAt
_ = share.UpdatedAt
