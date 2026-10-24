# Smartsheet Deprecation Scanner

A Claude Code skill that scans a codebase for usage of deprecated [Smartsheet API](https://developers.smartsheet.com/api/smartsheet) endpoints, query parameters, request/response fields. It outputs a structured markdown report with file paths, line numbers, code snippets, and migration guidance.

Supports SDK-based and direct HTTP usage across Python, TypeScript, Java, C#, Go, Ruby, and PHP.

## Install

```bash
npx skills add https://github.com/smartsheet/smartsheet-deprecation-scanner
```

## Usage

In any Claude Code session, navigate to the codebase you want to scan and run:

```
/smartsheet-deprecation-scanner
```

The skill checks the [Smartsheet changelog](https://developers.smartsheet.com/api/smartsheet/changelog) for new deprecations before scanning, and alerts you if the deprecation database needs updating.
