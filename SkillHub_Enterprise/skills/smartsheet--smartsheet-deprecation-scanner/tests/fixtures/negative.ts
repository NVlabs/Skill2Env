// CAT1 negatives: "share" without deprecated SS method/path context
const shareholders = company.getShareholders();
const sharePointSite = "https://myco.sharepoint.com";
const isShareable: boolean = resource.isShareable;
const shareCount = inventory.count;

// CAT2 negatives: "home" and "personal" NOT in API URL context
const homeDir = os.homedir();
const homepage = "https://example.com/homepage";
const hasPersonalData: boolean = record.hasPersonalData;
const personalEmail = profile.personalEmail;
const destination = "workspace";
// Safe replacement paths
const safe1 = `${base}/folders/${folderId}/children`;
const safe2 = `${base}/folders/${folderId}/metadata`;
const safe3 = `${base}/workspaces/${wsId}/children`;
const safe4 = `${base}/workspaces/${wsId}/metadata`;

// CAT3 negatives: "templates" as local asset path, not SS API
const localTemplate = "templates/email_template.html";
const templateDir = path.join("templates", "output");

// CAT4 negatives: "page" NOT at param-assignment boundary
const pageTitle = "Report Page";
const hasNextPage = paginator.hasNextPage();
const pdfPage = document.getPage(3);
const pagesToRender = pdf.pageCount;

// CAT6 negatives: file system copy (not SS SDK)
await fs.cp(srcFolder, dstFolder, { recursive: true });

// CAT7 negatives: viewer-related code without quotes around the word, no seat-type context
const isViewerMode: boolean = config.isViewerMode;
const viewerComponent = new ViewerComponent();
const viewerCount = session.viewerCount;

// CAT8 negatives: timestamp/count fields via object literal (no dot accessor)
const fields = {
    createdAt: new Date(),
    updatedAt: new Date(),
    totalCount: 0,
};
// pageSize as a non-SS local config value accessed via method (not object key)
const maxItems = localPaginator.getPageLimit();
