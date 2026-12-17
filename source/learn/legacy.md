# Legacy Fortran code

## Compile the original program

Modern Fortran compilers accept most older standard Fortran, so try building the program before rewriting it.
Compilers usually recognize fixed-form source by its `.f` or `.for` extension.
If the filename uses another extension, select fixed form explicitly (for example, with GNU Fortran's `-ffixed-form`).
For older extensions, try [GNU Fortran](https://gcc.gnu.org/onlinedocs/gfortran/Fortran-Dialect-Options.html) with `gfortran -std=legacy` or NAG Fortran with `nagfor -dusty`.
Intel (`ifx` and `ifort`) and NVIDIA (`nvfortran`) accept many legacy extensions by default.
Their standards checks (`-stand` and `-Mstandard`, respectively) diagnose nonstandard code and can break builds that treat warnings as errors.
Save the output for a familiar input so you can check it after each change.

## Build with f2c when a Fortran compiler is unavailable

If you cannot install a Fortran compiler, [Netlib's f2c](https://www.netlib.org/f2c/) translates Fortran 77 into C.
It does not support free-form source or Fortran 90 and later.
The generated C lets you build the program with a C compiler, but the translation does not modernize it.

## Declare variables before making other edits

As your first source change, add `implicit none` to every program unit, even if you plan to move to another language.
Compile again and check each undeclared name because a misspelling may have silently introduced a different variable.
See [implicit typing pitfalls](quickstart/gotchas.md) and the [module and program guidelines](best_practices/modules_programs.md).
Fortran 2018's stricter `implicit none (type, external)` also requires an explicit interface or an `external` declaration for external procedures.

## Analyze and refactor the code

The [Fortran Tools catalog](https://github.com/Beliavsky/Fortran-Tools) lists aids for understanding a program before changing it.
Commercial options include [plusFORT](https://fortran.uk/plusfortmanual/spag.html) for restructuring code, [fpt](https://simconglobal.com/fpt_ref_modernising_fortran.html) for modernizing source, and [Codee](https://www.codee.com/) for static analysis.
Free options include [CamFort](https://github.com/camfort/camfort) for program analysis and [ftnchek](https://www.dsm.fordham.edu/~ftnchek/) for finding inconsistencies in Fortran 77 and earlier code.

## Find experienced help

People who work with both legacy and modern Fortran and already use these tools can often modernize a program faster than a team doing it for the first time.
Describe your compiler, codebase, and goals on [Fortran Discourse](https://fortran-lang.discourse.group/) to ask for help.

## Call Fortran from Python

[NumPy's F2PY](https://numpy.org/doc/stable/f2py/) is the usual way to wrap Fortran routines in a Python extension so callers can use them without learning Fortran.
If the routines already expose a C interface in a shared library, Python's `ctypes` can call them through that interface.
The [Python and Fortran Rosetta Stone](rosetta_stone.md) compares idioms in the two languages and does not cover interoperability.

## Call Fortran from C and C++

Fortran 2003 standardized the C interface described on the homepage.
Give boundary procedures explicit interfaces with `bind(c)` and use interoperable types for their arguments and results.
See the quickstart for [numeric kinds from `iso_c_binding`](quickstart/variables.md#floating-point-precision) and [derived types with `bind(c)`](quickstart/derived_types.md#options-to-declare-a-derived-type).
In C++, declare the corresponding functions with C linkage (`extern "C"`).

## Evaluate source-to-source translators

[Fortran2Cpp](https://github.com/bin123apple/Fortran2Cpp) explores translating Fortran into C++.
[Loki](https://github.com/ecmwf-ifs/loki) is source-to-source tooling developed for ECMWF's Integrated Forecasting System.
[ROSE](https://github.com/rose-compiler/rose) is compiler infrastructure on which developers can build translations.
Translator output usually needs hand repair before it is a finished port.
Compare its results with those from the original program.
