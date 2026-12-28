# Debugging your programs

Even when a Fortran program compiles without errors, it can still produce
unexpected results or crash at run time. Compilers and interactive debuggers
provide tools to help locate and fix these issues quickly.

## Compiler warnings and runtime checks

Before reaching for a debugger, ask the compiler to check your code as strictly
as possible:

- **Enable warnings** (such as `-Wall -Wextra` in `gfortran`): catches common
  mistakes like unused variables, type mismatches, or variables used before
  being initialised.
- **Include debug symbols** (`-g`): embeds source file names, line numbers, and
  variable information into the executable so error messages and debuggers can
  map machine instructions back to your Fortran source code.
- **Disable optimisation** (`-O0`): prevents the compiler from reordering or
  optimising away variables, ensuring execution follows your source lines
  predictably.
- **Enable runtime checks** (`-fcheck=all` and `-fbacktrace` in `gfortran`):
  detects issues such as out-of-bounds array indexing, invalid substring
  bounds, and prints a call stack when a runtime error occurs.

Consider the following program, `bounds_demo.f90`, which writes past the end of
an array:

```fortran
program bounds_demo
    implicit none
    integer :: a(3), i

    do i = 1, 4
        a(i) = i * 10
    end do
    print *, a
end program bounds_demo
```

Compiling with debug symbols and runtime checks:

```console
$ gfortran -g -O0 -Wall -Wextra -fcheck=all -fbacktrace bounds_demo.f90 -o bounds_demo
$ ./bounds_demo
At line 6 of file bounds_demo.f90
Fortran runtime error: Index '4' of dimension 1 of array 'a' above upper bound of 3
```

Without `-fcheck=all`, this program might silently corrupt memory or crash with
an unhelpful segmentation fault. Other Fortran compilers provide similar flags
(for example, `-check all -traceback` in Intel `ifx`).

## Using an interactive debugger

When a bug is harder to spot from warnings or runtime messages alone, an
interactive debugger such as **GDB** (`gdb`, part of GNU) or **LLDB** (`lldb`,
part of LLVM) lets you pause execution and inspect program state directly.

Compile your program with `-g -O0` and launch it under `gdb`:

```console
$ gfortran -g -O0 my_program.f90 -o my_program
$ gdb ./my_program
```

Inside the debugger prompt, a few essential commands cover most workflows:

| Command | Short | Description |
| --- | --- | --- |
| `break <line>` | `b` | Pause execution when reaching `<line>` (or `<file>:<line>` / `<subroutine>`) |
| `run` | `r` | Start running the program |
| `next` | `n` | Execute the next line, stepping over procedure calls |
| `step` | `s` | Execute the next line, stepping into procedure calls |
| `print <var>` | `p` | Display the current value of variable `<var>` |
| `backtrace` | `bt` | Show the current call stack |
| `continue` | `c` | Resume execution until the next breakpoint or program exit |
| `quit` | `q` | Exit the debugger |

For example, to pause at line 6 of `bounds_demo.f90`, run until the
breakpoint, and inspect `i`:

```console
(gdb) break bounds_demo.f90:6
(gdb) run
(gdb) print i
$1 = 1
(gdb) continue
```

Many editors and IDEs—such as Visual Studio Code (with Fortran and C/C++
debugging extensions)—wrap `gdb` or `lldb` in a graphical interface so you can
set breakpoints, step through lines, and inspect variables directly in your
editor.
