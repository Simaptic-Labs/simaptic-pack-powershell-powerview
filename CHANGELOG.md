# Changelog

All notable changes to `simaptic-pack-powershell-powerview` are documented here, in the
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format. Versions follow
[semver](https://semver.org): patch for a module fix, minor for a new module or
option, major for a removed or renamed module or a removed option.

## [1.0.2]

### Fixed

- Every module loads on Simaptic CE. In 1.0.0, 2 of its 34 modules were skipped at
  install, because they import the old `empire` package.

## [1.0.0]

### Added

- Initial release: the `powershell-powerview` modules, split from Empire core.
