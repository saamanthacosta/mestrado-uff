## ADDED Requirements

### Requirement: Categorized reference landing page
The workspace SHALL provide a `README.md` that separates general UFF graduate-program information from resources specific to the 2026.2 semester.

#### Scenario: Review general information
- **WHEN** a user opens the workspace `README.md`
- **THEN** the program page, master's curriculum, and course syllabus links are grouped under general information

#### Scenario: Review semester information
- **WHEN** a user opens the 2026.2 section
- **THEN** the SAPOS enrollment and 2026.2 class schedule links are grouped together

### Requirement: Independent project workspace
The workspace SHALL keep `mestrado-uff` as an independently cloned Git repository and SHALL exclude its contents from the outer workspace repository.

#### Scenario: Clone survival guide
- **WHEN** the workspace is provisioned
- **THEN** the survival-guide repository exists at `mestrado-uff` with its original Git remote

#### Scenario: Inspect workspace changes
- **WHEN** Git status is run at the workspace root
- **THEN** nested project contents are not reported as outer-repository changes

### Requirement: Obsidian vault
The workspace SHALL be usable as an Obsidian vault rooted at the `uff` directory and SHALL avoid tracking volatile machine-specific workspace state.

#### Scenario: Open workspace in Obsidian
- **WHEN** the `uff` directory is selected as an Obsidian vault
- **THEN** the tracked minimal Obsidian configuration and Markdown landing page are available

### Requirement: Existing automation preservation
The workspace SHALL retain the existing `watch_uff_resultado.py` script without behavior changes and include it among intended workspace files.

#### Scenario: Validate monitoring script
- **WHEN** the script is compiled with the Python standard-library compiler
- **THEN** syntax validation succeeds without requiring third-party dependencies
