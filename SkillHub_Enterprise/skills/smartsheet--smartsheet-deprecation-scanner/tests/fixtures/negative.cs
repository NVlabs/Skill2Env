// CAT1 negatives: "share" without deprecated SS method/path context
using SharePoint.Client;
bool isShareable = resource.IsShareable;
var shareholderList = company.GetShareholders();
int shareCount = inventory.Count;

// CAT2 negatives: "home" and "personal" NOT in API URL context
string homeDir = Environment.GetFolderPath(Environment.SpecialFolder.UserProfile);
string homepage = "https://example.com/homepage";
bool hasPersonalData = record.HasPersonalData;
string personalEmail = profile.PersonalEmail;
string destination = "workspace";
// Safe replacement paths
string safeUrl1 = $"{base}/folders/{folderId}/children";
string safeUrl2 = $"{base}/folders/{folderId}/metadata";
string safeUrl3 = $"{base}/workspaces/{wsId}/children";
string safeUrl4 = $"{base}/workspaces/{wsId}/metadata";

// CAT3 negatives: "templates" as local resource, not SS API
string localTemplate = "templates/email_template.html";
string templateDir = Path.Combine("templates", "output");

// CAT4 negatives: "page" NOT at param assignment boundary
string pageTitle = "My Report";
bool hasNextPage = paginator.HasNextPage;
var doc = document.GetPage(3);
int pagesToRender = pdf.PageCount;

// CAT6 negatives: file system copy (not SS SDK)
File.Copy(source, destination, overwrite: true);

// CAT7 negatives: viewer-related code without quotes around the word, no seat-type context
bool isViewerMode = config.IsViewerMode;
ViewerControl ctrl = new ViewerControl();
int viewerCount = session.ViewerCount;

// CAT8 negatives: timestamp/count fields via dict key (no dot prefix)
var fields = new Dictionary<string, object>
{
    { "createdAt", DateTime.Now },
    { "updatedAt", DateTime.Now },
    { "totalCount", 0 },
    { "resultsPerPage", 25 }
};
