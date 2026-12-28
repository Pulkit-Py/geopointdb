# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `get_coordinates` accepts an optional `country` to distinguish same-named cities.

## [1.3.0]

### Added
- `db_file` and `csv_file` now work: search your own SQLite database or CSV file.

### Fixed
- The test suite runs again and covers the included database.
- Works on Python 3.7 and 3.8, as documented.
- Removed unused packages that were wrongly listed as requirements.

## Earlier changes

### Added
- Initial project setup with basic functionality
- SQLite database integration for city lookups
- Support for finding cities by name and getting coordinates
- Comprehensive test suite
- Documentation and examples

### Changed
- Improved error handling and input validation
- Enhanced type hints throughout the codebase
- Updated documentation with better examples

## [1.0.0] - 2025-09-13

### Added
- Initial stable release
- Support for 200,000+ cities worldwide
- Basic geolocation functionality
- Offline-first architecture

### Fixed
- Fixed database connection handling
- Improved error messages for better debugging
- Fixed type hints for better IDE support
