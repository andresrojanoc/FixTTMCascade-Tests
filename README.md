# FixTTMCascade Validation Tests

## Files

The following files are used for the validation tests:

- `Ce_W.txt`: Table file with varying Ce.
- `Ce_W_const.txt`: Table file with constant Ce.
- `Ta.py`: Script for the atomic temperature analysis.
- `Te.py`: Script for the electronic temperature analysis.
- `Tinit`: Initial electronic temperature grid file.
- `W.eam`: EAM potential file for W.
- `equi.tar.gz`: Compressed configuration file.
- `fix_ttm_cascade.cpp`: FixTTMCascade implementation file.
- `fix_ttm_cascade.h`: FixTTMCascade header file.
- `ke_W.txt`: Table file with varying ke.
- `ke_W_const.txt`: Table file with constant ke.

To extract the configuration files from the compressed file, use the following command:

```
tar -xzvf equi.tar.gz
```

## Methodology

- Each test is run for 5000 steps (ca. 4.5 ps), as the defect counts become approximately static in time after this elapsed simulation time.
- The temperature analysis scripts `Ta.py` and `Te.py` are executed as `python Ta.py CIT.out` and `python Te.py tmp.dump` (or the corresponding `<temperature_grid_file>`). Giving a `CIT.out.Ta` or `tmp.dump.Te` file with the min, max, and mean temperatures in the grids for each time step in the grid file.
- To compare against the results of `ttm/grid`, the reference files contained in the `original` folder are used, except for the `infile` test.
- To compare between cases (e.g.,`ttm/cascade` vs `ttm/grid`), The logfiles (e.g., log.cascade vs log.grid), electronic temperature grid (e.g., tmp.dump vs tmp_grid.dump), and the atomic temperature grid files (e.g., CIT.out vs CIT_grid.out) are evaluated.
- The electronic and atomic temperature files output values at 0 and 5000 steps, except for the tests where the temperature evolution is monitored, i.e., `cetab`, `ketab`, `cutoff`, `offset`.
- In `cetab`, `ketab`, `cutoff`, and `offset` tests, the electronic and atomic temperatures are given in three files. One file where they are given at 0 and 5000 steps (e.g., `tmp_const.dump`). A second file where they are given every 20 steps from 0 to 500 (e.g., `tmp_const1.dump`). A third file where they are given every 100 steps from 500 to 5000 (e.g., `tmp_const2.dump`).
- To enable debugging messages, I use the modified `fix_ttm_cascade.cpp` located in the corresponding test subfolder.
- In  `cetab`, `ketab`, `cutoff`, `offset` tests contained std.out files that read the debugging messages from the modified `fix_ttm_cascade.cpp`.

## Tests

### original

`ttm/cascade` and `ttm/grid` are run with the same parameters.

The results from `ttm/grid` and `ttm/cascade` are the same for 5000 steps.

---

### cetab_const

`ttm/cascade` is run reading the electronic specific heat (Ce) from a table (`Ce_W_const.txt`) where all values are the same as in `ttm/grid`.

The results are the same when reading Ce from a table in `ttm/cascade` and using `ttm/grid` with the same value.

---

### ketab_const

`ttm/cascade` is run reading the electronic thermal conductivity (ke) from a table (`ke_W_const.txt`) where all values are the same as in `ttm/grid`.

The results are the same when reading ke from a table in `ttm/cascade` and using `ttm/grid` with the same value.

---

### cetabketab_const

`ttm/cascade` is run reading Ce and ke from tables (`Ce_W_const.txt` and `ke_W_const.txt`) where all values are the same as in `ttm/grid`.

The results are the same when reading Ce and ke from tables in `ttm/cascade` and using the same values in `ttm/grid`.


---

### infile

`ttm/cascade` and `ttm/grid` are run with the same parameters reading the electronic grid temperatures from a file.

The results from `ttm/grid` and `ttm/cascade` are the same for 5000 steps.

---

### cetab

The fix_ttm_cascade.cpp file contained in this folder is used to enable debugging messages.

`ttm/cascade` is run reading Ce from a table (`Ce_W.txt`) and passing it as a constant.

Debugging messages are output to verify that the value of Ce is correctly interpolated in the center cell when using the table.

Debugging messages are output to verify that the value of Ce is correctly obtained in the center cell when passing a constant value.

The expected interpolated and parsed results are obtained when reading from a table and using a constant value for Ce, as observed in the debugging messages on the `std_table.out` and `std_const.out` files.

The larger heat capacity values provided by the table result in smaller changes in the electronic temperature during the early stages of the cascade.

The integrated Ce is exactly: `C_e * T_e`, when using a constant.

The integrated Ce is smaller than: `C_e(T_e) * T_e`, when using a table due to the variation of Ce at lower temperatures at the evaluated point.

The integrated Ce when using a table is larger than: `C_e * T_e`, where `C_e` is the constant value of Ce used in the constant value case.

---

### cetabnopka

`ttm/cascade` is run reading Ce from a table (`Ce_W.txt`) and `ttm/grid` with no PKA to see how the system evolves.

`2tmd.profile` and `2tmd_grid.profile` files are generated with the energy of the electronic subsystem and the energy transferred from the electronic to the atomic subsystem.

Equivalent behavior in the total energy of the electronic subsystem and the energy transferred from the electronic to the atomic subsystem is observed between the two cases.

---

### ketab

The fix_ttm_cascade.cpp file contained in this folder is used to enable debugging messages.

`ttm/cascade` is run reading ke from a table (`ke_W.txt`) and passing it as a constant.

Debugging messages are output to verify that the value of ke is correctly interpolated in the center cell.

The expected interpolated and parsed results are obtained when reading from a table and using a constant value for the ke, as observed in the debugging messages on the `std_table.out` and `std_const.out` files.

The debugging messages contain:

- Neighboring electronic temperatures: T_x_minus, T_x_plus, T_y_minus, T_y_plus, T_z_minus, T_z_plus.
- Neighboring thermal conductivities: ke_x_minus, ke_x_plus, ke_y_minus, ke_y_plus, ke_z_minus, ke_z_plus.
- The heat flux gradient computed in the cell.

The `heat_flux_gradient.py` script is used to verify that the heat flux gradient computed from the neighboring electronic temperatures and thermal conductivities is the same (within floating-point precision) as the value output from the debugging message.

The `std_const.out` file shows that the second term of the heat flux gradient: `\nabla k \nabla T` is zero for a constant electronic thermal conductivity.

As the table allows higher conductivity, the energy is spread more rapidly and the electronic temperatures show lower values.

---

### ketabnopka

`ttm/cascade` is run reading ke from a table (`ke_W.txt`) with no PKA to see how the system evolves.

`2tmd.profile` files is generated with the energy of the electronic subsystem and the energy transferred from the electronic to the atomic subsystem.

The `2tmd.profile` file is compared with the `2tmd_grid.profile` in the `cetabnopka` folder.

Equivalent behavior in the total energy of the electronic subsystem and the energy transferred from the electronic to the atomic subsystem is observed between the two cases.

---

### cutoff

The fix_ttm_cascade.cpp file contained in this folder is used to enable debugging messages.

`ttm/cascade` is run with and without the cutoff keyword.

Debugging messages are output when the velocity of the atom exceeds the cutoff velocity, as observed in the debugging messages on the `std_cutoff.out` and `std_nocutoff.out` files.

The debugging messages contain:

- `gamma1` (stopping);
- `gamma2` (electron-phonon coupling);
- `gfactor1[type[i]]`

where `gamma1` is:

- `-0.02095903934256` with cutoff;
- `-0.026038748332311363` without cutoff.

With cutoff:

`gamma1 = gfactor1[type[i]] * gamma_s / gamma_p`

Without cutoff:

`gamma1 = gfactor1[type[i]] * (gamma_s + gamma_p) / gamma_p`

where:

- `gfactor1[type[i]] = -0.00507970898975136`
- `gamma_s = 1.1*183.84`
- `gamma_p = 0.2666*183.84`

Here, `gamma2` is zero with cutoff and non-zero without cutoff because the electron-phonon coupling is disabled/enabled depending on the cutoff condition.

In agreement with the results presented here:

https://doi.org/10.1088/1361-648X/ad4941

The electronic temperatures (minimum, maximum, and mean) are higher at the early stages of the cascade without cutoff due to electron-phonon coupling being enabled.

The atomic temperatures are filtered to avoid particles moving above the cutoff velocity.

The filtered atomic temperature evolves more gradually (max and mean) with time using the cutoff keyword.

---

### cutoffnopka

`ttm/cascade` is run with the cutoff keyword to see how the system evolves.

`2tmd.profile` files is generated with the energy of the electronic subsystem and the energy transferred from the electronic to the atomic subsystem.

The `2tmd.profile` file is compared with the `2tmd_grid.profile` in the `cetabnopka` folder.

The results from `ttm/grid` and `ttm/cascade` are the same for 5000 steps because all particles move below the cutoff velocity.

---

### offset

The fix_ttm_cascade.cpp file contained in this folder is used to enable debugging messages.

`ttm/cascade` is run with `offset = 0.1`.

Debugging messages are output when the velocity of the atom exceeds the cutoff velocity, as observed in the debugging messages on the `std_offset.out` and `std_nooffset.out` files.

The debugging messages contain:

- `gamma1` (stopping);
- `gamma2` (electron-phonon coupling);
- `gfactor1[type[i]]`

where:

- `gamma1 = -0.02095903934256`
- `gamma2 = 0`

because the electron-phonon coupling is disabled.

After the time offset:

- `gamma1 = -0.026038748332311363`
- `gamma2` is non-zero

because the electron-phonon coupling is enabled.

`ttm/cascade` is run using `offset = 0.0`.

Here, at all times:

- `gamma1 = -0.026038748332311363`
- `gamma2` is non-zero.

Moreover, as electron-phonon coupling is disabled when `offset = 0.1`, less energy is deposited into the electronic subsystem leading to lower electronic temperatures at the early stages of the cascade.

---

### offsetnopka

`ttm/cascade` is run using `offset = 0.1` and no PKA.

In this case:

- The total energy of the electronic subsystem is constant until the time offset.
- The energy transferred from the electronic subsystem to the atomic subsystem is zero until the time offset.
- The electronic temperature (minimum, maximum, and mean) remains at 300 K until the time offset.

Furthermore, at the time offset, the energy transfer starts.
