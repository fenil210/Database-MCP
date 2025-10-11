# Version 0.2.0 - Changes for PyPI Users

## What's New

### Added `--init` Command

Users can now generate a sample config.json file automatically:

```bash
db-mcp --init
```

This creates a config.json with examples for PostgreSQL, MySQL, and SQLite databases.

### Improved User Experience for PyPI Installation

**Before (v0.1.0):**

* Users had to manually create config.json from scratch
* No clear guidance on configuration format
* Required cloning the repository to see examples

**After (v0.2.0):**

1. Install: `pip install db-mcp`
2. Generate config: `db-mcp --init`
3. Edit config.json with your database details
4. Run: `db-mcp --config config.json`

### Updated Documentation

* README.md now focuses on PyPI installation first
* Removed "Publishing to PyPI" section (not relevant for end users)
* Added comprehensive INSTALLATION_GUIDE.md specifically for PyPI users
* Improved troubleshooting section
* Added step-by-step configuration examples

### Better Error Messages

* More helpful error when --config is missing
* Clear instructions in help text
* Better guidance when config.json already exists

## Files Changed

### server.py

* Added `generate_example_config()` function
* Updated `main()` to support `--init` flag
* Improved argument parser with examples
* Made `--config` optional when using `--init`

### README.md

* Restructured to prioritize PyPI installation
* Removed publishing instructions (moved to separate PUBLISHING.md if needed)
* Added "Quick Start" section at the top
* Expanded troubleshooting section
* Added changelog section

### New Files

* INSTALLATION_GUIDE.md - Detailed guide for PyPI users
* CHANGES.md - This file

## Migration Guide

### If You're Currently Using v0.1.0

No changes needed! Your existing config.json and setup will continue to work.

### If You're Installing Fresh

Follow the new simplified process:

```bash
pip install db-mcp
db-mcp --init
# Edit config.json
db-mcp --config config.json
```

## Breaking Changes

**None!** This is a backward-compatible update.

## Bug Fixes

None in this release (focused on user experience improvements).

## Next Release Plans (v0.3.0)

Potential features under consideration:

* Configuration validation tool
* Interactive configuration wizard
* Support for additional database types
* Query history/logging
* Performance monitoring

## Feedback

Please open an issue on GitHub if you have suggestions or find bugs:
https://github.com/fenil210/Database-MCP/issues
