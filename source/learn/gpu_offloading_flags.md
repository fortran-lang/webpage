# `do concurrent` and OpenMP GPU Offloading Flags

This page provides a central quick-reference for compiler flags used to offload
Fortran **`do concurrent`** loops and **OpenMP target regions** (`!$omp target`)
to GPUs across major Fortran compilers.

Because GPU offloading flags and maturity vary significantly by compiler and
hardware vendor, always verify against your installed compiler version's
documentation.

## Quick comparison

| Compiler | `do concurrent` GPU offload | OpenMP GPU offload | Diagnostic / info flag |
| --- | --- | --- | --- |
| **NVIDIA `nvfortran`** | `-stdpar=gpu` | `-mp=gpu -gpu=cc<XX>` | `-Minfo=accel`, `-Minfo=mp` |
| **Intel `ifx`** | `-fiopenmp -fopenmp-targets=spir64 -fopenmp-target-do-concurrent` | `-fiopenmp -fopenmp-targets=spir64` | `-qopt-report` |
| **LLVM `flang`** | `-fopenmp -fdo-concurrent-to-openmp=device` (+ target flags) | `-fopenmp -fopenmp-targets=<triple>` | — |
| **AMD `amdflang`** | `-fopenmp -fdo-concurrent-to-openmp=device --offload-arch=<arch>` | `-fopenmp --offload-arch=<arch>` | — |
| **HPE Cray `ftn`** | Depends on loaded `PrgEnv` / accel module | `-fopenmp` (with `craype-accel-*` module) | `-h msgs` |
| **GNU `gfortran`** | Experimental / limited (primarily CPU via OpenMP) | Experimental (`-fopenmp -foffload=...`) | `-fopt-info` |

## Minimal example

### `do concurrent`

```fortran
program saxpy_dc
  implicit none
  integer, parameter :: n = 1000000
  real :: a = 2.0
  real, allocatable :: x(:), y(:)
  integer :: i

  allocate(x(n), y(n))
  x = 1.0
  y = 0.0

  do concurrent (i = 1:n)
    y(i) = a * x(i) + y(i)
  end do

  print *, y(1), y(n)
end program saxpy_dc
```

### OpenMP `target`

```fortran
program saxpy_omp
  implicit none
  integer, parameter :: n = 1000000
  real :: a = 2.0
  real, allocatable :: x(:), y(:)
  integer :: i

  allocate(x(n), y(n))
  x = 1.0
  y = 0.0

  !$omp target teams distribute parallel do map(to: x) map(tofrom: y)
  do i = 1, n
    y(i) = a * x(i) + y(i)
  end do

  print *, y(1), y(n)
end program saxpy_omp
```

## Compiler-by-compiler flags

### NVIDIA HPC SDK (`nvfortran`)

- **`do concurrent` offload** (uses CUDA Unified Memory by default):

  ```sh
  nvfortran -O3 -stdpar=gpu -Minfo=accel saxpy_dc.f90 -o saxpy_dc
  ```

- **OpenMP target offload:**

  ```sh
  nvfortran -O3 -mp=gpu -gpu=cc80 -Minfo=mp saxpy_omp.f90 -o saxpy_omp
  ```

  Replace `cc80` with your GPU's compute capability (for example, `cc70` for
  Volta, `cc80` for Ampere, `cc89` for Ada Lovelace, or `cc90` for Hopper).

- **Helpful flags:**
  - `-stdpar=multicore` targets multi-core CPUs instead of a GPU.
  - `-Minfo=accel` / `-Minfo=mp` reports which loops and data regions were offloaded.

### Intel oneAPI (`ifx`)

- **`do concurrent` offload** (via the OpenMP target backend):

  ```sh
  ifx -O3 -fiopenmp -fopenmp-targets=spir64 -fopenmp-target-do-concurrent saxpy_dc.f90 -o saxpy_dc
  ```

  You can control implicit data mapping with
  `-fopenmp-do-concurrent-maptype-modifier=<none|present|always>` (for example,
  `present` avoids redundant transfers when data is already mapped).

- **OpenMP target offload (Intel GPUs):**

  ```sh
  ifx -O3 -fiopenmp -fopenmp-targets=spir64 saxpy_omp.f90 -o saxpy_omp
  ```

  For ahead-of-time (AOT) compilation targeting a specific Intel GPU device ID,
  use `-fopenmp-targets=spir64_gen -Xs"-device <id>"`.

### LLVM Flang (`flang`)

Upstream LLVM `flang` lowers `do concurrent` to OpenMP constructs when
requested:

- **`do concurrent` offload:**

  ```sh
  flang -O3 -fopenmp -fdo-concurrent-to-openmp=device --offload-arch=sm_80 saxpy_dc.f90 -o saxpy_dc
  ```

- **OpenMP target offload:**

  ```sh
  # NVIDIA target
  flang -O3 -fopenmp -fopenmp-targets=nvptx64-nvidia-cuda saxpy_omp.f90 -o saxpy_omp

  # AMD target
  flang -O3 -fopenmp -fopenmp-targets=amdgcn-amd-amdhsa --offload-arch=gfx90a saxpy_omp.f90 -o saxpy_omp
  ```

### AMD ROCm (`amdflang`)

Specify your AMD GPU architecture with `--offload-arch=<arch>` (for example,
`gfx908` for MI100, `gfx90a` for MI200 series, or `gfx940`/`gfx942` for MI300
series):

- **`do concurrent` offload:**

  ```sh
  amdflang -O3 -fopenmp -fdo-concurrent-to-openmp=device --offload-arch=gfx90a saxpy_dc.f90 -o saxpy_dc
  ```

- **OpenMP target offload:**

  ```sh
  amdflang -O3 -fopenmp --offload-arch=gfx90a saxpy_omp.f90 -o saxpy_omp
  ```

### HPE Cray (`ftn`)

On HPE Cray systems, the `ftn` wrapper typically picks up target architecture
flags from the loaded accelerator module (such as `craype-accel-nvidia80` or
`craype-accel-amd-gfx90a`):

```sh
ftn -O3 -fopenmp saxpy_omp.f90 -o saxpy_omp
```

Check your system's `PrgEnv-*` module documentation for `do concurrent`
offloading flags, as support depends on the underlying compiler backend.

### GNU Fortran (`gfortran`)

- Standard CPU OpenMP support uses `-fopenmp`.
- `gfortran` supports OpenMP offloading flags such as `-foffload=nvptx-none`,
  though full production GPU offloading for Fortran (and automatic
  `do concurrent` GPU offloading) remains limited compared to vendor compilers.
  Recent GCC work has added experimental `-fdo-concurrent-to-openmp` support.

## Tips for portable offloading

- Keep loop bodies pure and avoid side effects or implicit loop-carried
  dependencies inside `do concurrent`.
- Use compiler diagnostic flags (`-Minfo=accel`, `-Minfo=mp`, etc.) to confirm
  that loops are actually offloaded rather than silently falling back to the CPU.
- Prefer explicit OpenMP `map(...)` clauses when you need predictable data
  movement across host and device memory.
- Check the [Compilers](../compilers.md) page for general information on
  installing and choosing Fortran compilers.
