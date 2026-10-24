// CAT1 negatives
shareholders := company.GetShareholders()
shareCount := inventory.GetCount()

// CAT2 negatives: "home" and "personal" not in API URL context
homeDir := os.UserHomeDir()
homepage := "https://example.com/homepage"
personalData := record.PersonalData
destination := "workspace"
// Safe replacement paths
safe1 := baseURL + "/folders/" + folderID + "/children"
safe2 := baseURL + "/folders/" + folderID + "/metadata"
safe3 := baseURL + "/workspaces/" + wsID + "/children"

// CAT3 negatives: local template path
localTemplate := "templates/email_template.html"

// CAT4 negatives: "page" not at param-assignment boundary
pageTitle := "My Report"
hasNextPage := cursor.HasNextPage()
pdfPage := document.GetPage(3)

// CAT6 negatives: stdlib file copy
err := os.Link(src, dst)

// CAT7 negatives: viewer without quotes or seat-type context
isViewerMode := config.IsViewerMode
viewerCount := session.ViewerCount

// CAT8 negatives: fields set in a struct literal (no dot accessor on the left)
type LocalPage struct {
    CreatedAt time.Time
    UpdatedAt time.Time
    TotalCount int
    PageSize int
}
