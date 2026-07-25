## Context

`/Users/sam/Personal/uff` contains an existing UFF result-monitoring script but was not independently versioned. The directory must become a reusable workspace for multiple independent projects, an Obsidian vault, and a categorized reference hub without coupling nested repositories to the parent `/Users/sam/Personal` repository.

## Goals / Non-Goals

**Goals:**

- Version workspace-level documentation, OpenSpec artifacts, Obsidian configuration, and the existing script.
- Group stable graduate-program references separately from 2026.2 semester resources.
- Clone the survival guide into `mestrado-uff` as an independent Git repository.
- Keep the workspace repository clean while nested repositories and machine-local Obsidian state change.

**Non-Goals:**

- Modify the cloned guide repository.
- Publish the workspace or configure a remote.
- Download, mirror, or validate the contents of linked UFF PDFs.
- Change the monitoring script's behavior.

## Decisions

- Use `README.md` as the workspace landing note because it is rendered by Git hosting tools and Obsidian.
- Use `/Users/sam/Personal/uff` as the Obsidian vault root rather than adding another nesting layer.
- Keep `mestrado-uff` as an independent nested clone rather than a submodule, matching the workspace's multi-project purpose.
- Ignore `mestrado-uff/` from the workspace repository so the outer repository tracks only workspace-level assets and does not create an accidental embedded-repository entry.
- Track minimal Obsidian configuration while ignoring volatile workspace state.
- Organize links under general information and 2026.2 semester headings; place the program page, curriculum, and syllabus under general information, and enrollment plus class schedule under 2026.2.

## Risks / Trade-offs

- [Nested project content is not backed up by the workspace repository] → Keep each project as its own Git repository with its own remote.
- [External links may become stale] → Keep descriptive labels and semester grouping so replacements are straightforward.
- [Obsidian can generate machine-specific state] → Ignore volatile workspace and cache files.
- [Upstream cloned content is third-party code] → Do not execute it automatically and retain its original Git history.

## Migration Plan

1. Add workspace documentation, ignore rules, and minimal Obsidian configuration.
2. Clone the guide repository into `mestrado-uff`.
3. Verify the nested clone remote, workspace status, links, and Python syntax.
4. Commit only workspace-level assets after explicit approval.

Rollback consists of removing the newly created workspace files and independently cloned project; no remote or shared state is affected.

## Open Questions

None.

## Security Considerations

- **Data touched**: Public academic URLs, public repository files, local documentation, Obsidian settings, and the existing monitoring script.
- **Trust boundaries crossed**: HTTPS requests to GitHub and UFF; local Git, Python, and Obsidian processes.
- **Third-party trust**: GitHub and UFF host all external content; no package manager dependencies are added.
- **Persistence layer**: Local Git repositories and filesystem files only; volatile Obsidian state is ignored.
- **Privilege escalation surface**: None.
- **Override requests**: None.

## Residual Risk

The workspace depends on external hosts remaining available and on users reviewing upstream project content before execution.
