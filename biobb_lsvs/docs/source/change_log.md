# Biobb Large Scale Virtual Screening changelog

## [Unreleased]

## What's new in version [5.4.0](https://github.com/bioexcel/biobb_lsvs/releases/tag/v5.4.0)?

### Changes

* [UPDATE] Update to biobb_common 5.4.0: the smina command runs inside the sandbox, also in containers.
* [FIX] `smina_run`: `output_log_path` is optional, as documented (without it the command ended with `>`).
* [DOCS] `smina_run`: the `scoring` default (vina) is documented, the site coordinates file also accepts the `yaml` extension, as the block did, and the YAML and SDF files have their EDAM formats (they had the one of PDB).
* [CHANGE] `smina_run` reads the site coordinates file when it is launched, not when it is created: a missing file is reported by the input file check like the other inputs, and a step skipped by `restart` does not read it.
* [FIX] `smina_run`: `min_rmsd_filter` and `energy_range` are floats (smina accepts decimals, ie: a 0.5 Å RMSD filter); they were documented as integers from 1.
* [FIX] `smina_run`: the `seed` range is documented in the format of the other properties, so the JSON schema no longer marks `seed` as a workflow property.
* [DOCS] `smina_run`: the container properties document their real defaults (`container_volume_path` "/data", `container_shell_path` "/bin/bash -c"), the sample file links point to the `main` branch (the `master` links were broken), and the command line help describes the block instead of "Prepares input ligand for an smina Virtual Screening".
* [UPDATE] Python 3.11 to 3.13.

## What's new in version [5.1.0](https://github.com/bioexcel/biobb_lsvs/releases/tag/v5.1.0)?

### New features

* First release
* smina module: smina tool

