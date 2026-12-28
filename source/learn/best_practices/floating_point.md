# Floating Point Numbers

The default representation of floating point numbers is using single precision
(usually 32 bits / 4 bytes). For most applications a higher precision is required.
For this purpose a custom kind parameter can be defined.
The recommended way of defining kind parameters is to use

```fortran
integer, parameter :: dp = selected_real_kind(15)
```

For many purposes it also suffices to directly infer the kind parameter from
a literal like here

```fortran
integer, parameter :: dp = kind(0.0d0)
```

or to rename the imported kind parameter from the `iso_fortran_env` module

```fortran
use, intrinsic :: iso_fortran_env, only : dp => real64
```

For some insightful thoughts on kind parameters see
<a href="https://web.archive.org/web/20200930090137/https://stevelionel.com/drfortran/2017/03/27/doctor-fortran-in-it-takes-all-kinds/">Doctor Fortran in it takes all KINDs</a>.

It is recommended to have a central module to define kind parameters and include
them with use as necessary. An example for such a module is given with

```fortran
!> Numerical storage size parameters for real and integer values
module kind_parameter
   implicit none
   public

   !> Single precision real numbers, 6 digits, range 10⁻³⁷ to 10³⁷-1; 32 bits
   integer, parameter :: sp = selected_real_kind(6, 37)
   !> Double precision real numbers, 15 digits, range 10⁻³⁰⁷ to 10³⁰⁷-1; 64 bits
   integer, parameter :: dp = selected_real_kind(15, 307)
   !> Quadruple precision real numbers, 33 digits, range 10⁻⁴⁹³¹ to 10⁴⁹³¹-1; 128 bits
   integer, parameter :: qp = selected_real_kind(33, 4931)

   !> Char length for integers, range -2⁷ to 2⁷-1; 8 bits
   integer, parameter :: i1 = selected_int_kind(2)
   !> Short length for integers, range -2¹⁵ to 2¹⁵-1; 16 bits
   integer, parameter :: i2 = selected_int_kind(4)
   !> Length of default integers, range -2³¹ to 2³¹-1; 32 bits
   integer, parameter :: i4 = selected_int_kind(9)
   !> Long length for integers, range -2⁶³ to 2⁶³-1; 64 bits
   integer, parameter :: i8 = selected_int_kind(18)

end module kind_parameter
```

Floating point constants should always be declared including a kind parameter suffix:

```fortran
real(dp) :: a, b, c
a = 1.0_dp
b = 3.5_dp
c = 1.34e8_dp
```

It is safe to assign integers to floating point numbers without losing accuracy:

```fortran
real(dp) :: a
a = 3
```

In order to impose floating point division (as opposed to integer
division `3/4` equal to `0`), one can convert the integer to a floating
point number by:

```fortran
real(dp) :: a
a = real(3, dp) / 4  ! 'a' is equal to 0.75_dp
```

or simply separate the integer division with multiplication by `1.0_dp`

```fortran
real(dp) :: a
a = 3 * 1.0_dp / 4  ! 'a' is equal to 0.75_dp
```

To print floating point numbers without losing precision use the unlimited
format specifier `(g0)` or the exponential representation `(es24.16e3)`,
which will give you 17 significant digits of printout.

## Comparing Floating Point Numbers

Because binary floating point formats cannot represent most decimal fractions
exactly (for example, `0.1`), arithmetic operations can introduce small
rounding errors. As a result, direct equality checks with `==` or `/=` often
fail:

```fortran
real(dp) :: a, b
a = 0.1_dp + 0.2_dp
b = 0.3_dp
print *, a == b  ! prints F
```

Instead, compare floating point numbers by checking whether their difference
is within a chosen tolerance:

- **Absolute tolerance** (`abs(a - b) <= abs_tol`): useful when comparing
  values close to zero, where relative differences are not meaningful.
- **Relative tolerance** (`abs(a - b) <= rel_tol * max(abs(a), abs(b))`):
  scales with the magnitude of the operands, so it works across very large
  and very small non-zero numbers.

Combining both gives a general-purpose comparison function:

```fortran
elemental logical function is_close(a, b, rel_tol, abs_tol)
   real(dp), intent(in) :: a, b
   real(dp), intent(in), optional :: rel_tol, abs_tol
   real(dp) :: rtol, atol

   rtol = 1.0e-9_dp
   if (present(rel_tol)) rtol = rel_tol

   atol = 0.0_dp
   if (present(abs_tol)) atol = abs_tol

   is_close = abs(a - b) <= max(rtol * max(abs(a), abs(b)), atol)
end function is_close
```

The tolerances should reflect the precision of the type and the scale of the
problem. The intrinsic function `epsilon(1.0_dp)` returns the machine epsilon
for `real(dp)` (approximately `2.22e-16`), which provides a lower bound on
meaningful relative tolerances. Note that if `NaN` values may occur, they
should be checked explicitly with `ieee_is_nan` from the intrinsic
`ieee_arithmetic` module.

## Avoid Real Variables in `do` Loops

Using a `real` variable as a `do` loop counter was marked obsolescent in
Fortran 95 and deleted from the Fortran 2018 standard. Repeatedly adding a
floating point step accumulates rounding error, which can cause the loop
values to drift or the loop to execute an unexpected number of iterations:

```fortran
! Avoid: real loop counter (deleted in Fortran 2018)
real(dp) :: x
do x = 0.0_dp, 1.0_dp, 0.1_dp
   print *, x
end do
```

Instead, use an `integer` loop counter and compute the `real` value inside the
loop:

```fortran
integer :: i
integer, parameter :: n = 10
real(dp), parameter :: step = 0.1_dp
real(dp) :: x

do i = 0, n
   x = i * step
   print *, x
end do
```
