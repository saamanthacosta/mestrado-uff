## Why

The UFF materials currently lack a dedicated, versioned workspace that groups general graduate-program references, semester-specific links, local automation, and Obsidian notes. Creating one now provides a stable home for the 2026.2 semester and future independent projects.

## What Changes

- Initialize `uff` as an independent Git workspace and Obsidian vault.
- Add a categorized `README.md` with general program information and 2026.2 semester links.
- Preserve and track the existing UFF result-monitoring script.
- Clone the survival-guide repository as the independent `mestrado-uff` project.
- Keep nested project repositories and machine-specific Obsidian state outside the workspace repository history.

## Capabilities

### New Capabilities

- `uff-study-workspace`: Organizes UFF references, semester resources, local scripts, Obsidian configuration, and independent project repositories.

### Modified Capabilities

None.

## Impact

The change affects only local files under `/Users/sam/Personal/uff`, performs a read-only clone from GitHub, and introduces no runtime dependency or remote for the workspace repository.

## Security Considerations

- **Data touched**: Public academic links, public repository content, local Markdown, Obsidian configuration, and the existing public-page monitoring script; no PII, secrets, credentials, tokens, or customer content.
- **Trust boundaries crossed**: HTTPS network access to GitHub and UFF websites; local process and filesystem boundaries only.
- **Third-party trust**: GitHub-hosted source and UFF-hosted pages/PDFs; no new package dependencies.
- **Persistence layer**: Local Git files, Markdown, Obsidian metadata, and the independently cloned repository.
- **Privilege escalation surface**: None; no authentication, RBAC, sudo, IAM, or elevated execution.
- **Override requests**: None.

## Residual Risk

External links and cloned content may change upstream; users should review nested project content before executing it.
