# Fortran-lang history

## Creation

The effort to build a new community around Fortran started at the beginning of 2020
and was initially led by Ondřej Čertík [[1]][blog-ondrej] and Milan Curcic [[2]][blog-milan].
Starting in several discussions around ambitious proposals for the Fortran Standards
Committee, the Fortran Standard Library (`stdlib`) [[3]][issue-stdlib], the Fortran
Package Manager (`fpm`) [[4]][issue-fpm] and the [`fortran-lang.org`][webpage-orig]
webpage with new logo [[5]][issue-logo] were created.
With the new webpage and projects attracting more contributors, the Fortran-lang discourse
was created to provide a place for general discussions around all the things Fortran,
announcing newly started projects, getting help, etc.
Since its creation the Fortran-lang community was joined by hundreds of contributors.

[blog-ondrej]: https://ondrejcertik.com/blog/2021/03/resurrecting-fortran/
[blog-milan]: https://medium.com/modern-fortran/first-year-of-fortran-lang-d8796bfa0067
[issue-fpm]: https://github.com/j3-fortran/fortran_proposals/issues/55
[issue-stdlib]: https://github.com/j3-fortran/fortran_proposals/issues/104
[issue-logo]: https://github.com/j3-fortran/fortran_proposals/issues/47
[webpage-orig]: https://web.archive.org/web/20200504000648/https://fortran-lang.org/

## Incubator J3 repo

In late 2019, community members and Fortran Standards Committee representatives
created the [`j3-fortran/fortran_proposals`][j3-proposals] incubator repository
on GitHub to provide an open, public-facing space for discussing, drafting, and
tracking proposals for the Fortran standard. Early discussions in this repository
about standardizing common functionality and improving developer tooling directly
catalyzed the creation of `stdlib`, `fpm`, and the broader Fortran-lang organization.

[j3-proposals]: https://github.com/j3-fortran/fortran_proposals

## The Fortran Standard Library `stdlib`

Created in late 2019, the Fortran Standard Library provides
a community driven and agreed upon de facto "standard" library for Fortran.
The library is a collection of modules that provide a wide range of
functionality, including: containers, sorting, searching, linear algebra,
utilities, fast Fourier transforms, and more. Its first release (0.1.0) was
published in October 2021.

Find out more about `stdlib` on our [website](https://stdlib.fortran-lang.org/)
and on [GitHub](https://github.com/fortran-lang/stdlib).

## The Fortran Package Manager `fpm`

Fortran Package Manager (fpm) is a package manager and build system for Fortran.
Its key goal is to improve the user experience of Fortran programmers.
It does so by making it easier to build your Fortran program or library, run the
executables, tests, and examples, and distribute it as a dependency to other
Fortran projects.
In 2020, `fpm` transitioned from its initial Haskell prototype to a pure Fortran
implementation.
Fpm's user interface is modeled after [Rust's Cargo](https://doc.rust-lang.org/cargo/),
so if you're familiar with that tool, you will feel at home with fpm.
Fpm's long term vision is to nurture and grow the ecosystem of modern Fortran
applications and libraries.

Find out more about `fpm` on our [website](https://fpm.fortran-lang.org/)
and on [GitHub](https://github.com/fortran-lang/fpm).

## Fortran Discourse

Established in 2020 alongside `fortran-lang.org`, the
[Fortran-lang Discourse][discourse] forum provides a central, welcoming space
for the global Fortran community. Users and developers gather there to ask for
help, announce new projects and releases, discuss language proposals, share
job postings, and coordinate Fortran-lang activities such as the monthly
community calls.

## Fortran Package Index

Launched with the `fortran-lang.org` website in 2020, the
[Fortran Package Index](https://fortran-lang.org/packages/) serves as a
community-curated directory of open-source Fortran libraries, applications, and
developer tools. Contributors regularly add new packages and maintain entries
to help users discover modern, actively maintained Fortran software across
scientific computing and engineering domains.

## Project migration to Fortran-lang

Over time crucial projects to the Fortran community were migrated to the
Fortran-lang organization to allow for community collaboration and to ensure
long-term sustainability of the projects.

### fftpack

`fftpack` is a modernized Fortran package for computing Fast Fourier Transforms
on real and complex data, based on the classic
[FFTPACK library from Netlib](http://www.netlib.org/fftpack/).
Adopted by Fortran-lang in mid-2021, the project provides bug fixes, modern
interfaces alongside the original API, and `fpm` packaging so it can easily be
used as a dependency.

Find out more about `fftpack` on [GitHub](https://github.com/fortran-lang/fftpack).

### minpack

`minpack` is a modernized, free-form Fortran port of the classic Fortran 77
MINPACK library for solving nonlinear equations and nonlinear least-squares
problems. Migrated to the Fortran-lang organization in late 2021 / early 2022,
it adds automated testing, `fpm` support, a C API, and Python bindings to keep
these established numerical algorithms accessible and maintainable.

Find out more about `minpack` on [GitHub](https://github.com/fortran-lang/minpack).

### test-drive

`test-drive` is a lightweight, procedural unit testing framework created by
[Sebastian Ehlert](https://github.com/awvwgk) and moved to the Fortran-lang
organization in September 2021. Designed for simplicity and compatibility with
`fpm`, CMake, and Meson, it quickly became the testing framework used by both
`stdlib` and `fpm`.

Find out more about `test-drive` on [GitHub](https://github.com/fortran-lang/test-drive).

### vscode-fortran-support

<!-- Migration date: 22-04-2022 -->

Modern Fortran for Visual Studio Code is feature-rich Visual extension
for Fortran originally created by
Miguel Carvajal and maintained by Giannis Nikiteas.
The extension migrated in early 2022 to the Fortran-lang organization
to improve integration with other Fortran-lang projects such as `fpm`
and allow for easier community collaboration.

Find out more about Modern Fortran for Visual Studio Code on
[VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=fortran-lang.linter-gfortran)
and on [GitHub](https://github.com/fortran-lang/vscode-fortran-support).

### fortls

<!-- Migration date: 28-11-2022 -->

`fortls` is a Fortran language server created by Giannis Nikiteas
in late 2019. The project started as a fork of the
archived project `fortran-language-server` but quickly diverged from it
both in terms of features and codebase. The project migrated to the
Fortran-lang organization in late 2022 to allow for easier community
collaboration.

Find out more about `fortls` on our [website](https://fortls.fortran-lang.org/)
and on [GitHub](https://github.com/fortran-lang/fortls).

## Fortran Publication

In 2021, Fortran-lang contributors published the arXiv preprint
[_Toward Modern Fortran Tooling and a Thriving Developer Community_][pub-arxiv],
documenting the motivation and goals of the community.
In April 2022, members of the Fortran-lang community published a paper in
Computing in Science & Engineering titled [_The State of Fortran_][pub-state-of-fortran]
providing an overview of the language and its ecosystem.
The paper focused on the ongoing efforts
of developing the Fortran standard library ([`stdlib`][webpage-stdlib])
and the Fortran package manager ([`fpm`][webpage-fpm]),
fostering a friendly and welcoming community online ([`Fortran-lang Discourse`][discourse]),
improving compiler support and language feature development.

[pub-arxiv]: https://arxiv.org/abs/2109.07382
[pub-state-of-fortran]: https://ieeexplore.ieee.org/document/9736688
[discourse]: https://fortran-lang.discourse.group/
[webpage-fpm]: https://fpm.fortran-lang.org/
[webpage-stdlib]: https://stdlib.fortran-lang.org/

## Google Summer of Code and Sovereign Tech Fund

In 2021, Fortran-lang participated in the
[Google Summer of Code (GSoC)][gsoc] program for the first time, mentoring
six students alongside NumFOCUS and LFortran on projects spanning `stdlib`,
`fpm`, and LFortran. Fortran-lang was selected again as a mentoring
organization for GSoC 2022, continuing to welcome new contributors to the
ecosystem.

In 2022, the Fortran Package Manager (`fpm`) was also selected for the
inaugural pilot round of the [Sovereign Tech Fund (STF)][stf], marking an
important milestone in public infrastructure funding for modern Fortran tooling.

[gsoc]: https://summerofcode.withgoogle.com/
[stf]: https://www.sovereign.tech/

## Fortran index

Founded in 2024 out of the _Back to the Fortran Future_ satellite event at
[RSECon 2024][rsecon24], [Fortran index][fortran-index] is a community-driven
hackathon series dedicated to improving the discoverability of Fortran
resources, documentation, and packages. Through regular collaborative
hackathons, participants work directly on curating and enhancing the
Fortran-lang website and [Package Index](https://fortran-lang.org/packages/).
In 2026, the effort was further supported by a
[CAKE fellowship][cake-fellowship] awarded to Joe Wallwork.

[rsecon24]: https://rsecon24.society-rse.org/
[fortran-index]: https://fortran-index.github.io
[cake-fellowship]: https://www.cake.ac.uk/ke-fellowships/cohort1#joe-wallwork

## Conferences and Events

Community gatherings and conferences have played a key role in bringing Fortran
developers together and showcasing modern tooling:

- **FortranCon 2020** (July 2020): The first international conference dedicated
  entirely to Fortran, held virtually with a keynote by Steve Lionel.
- **FortranCon 2021** (September 23–24, 2021): The second international Fortran
  conference, featuring a dedicated Fortran-lang minisymposium highlighting
  flagship projects and Google Summer of Code 2021 student presentations.
- **PackagingCon 2021 & 2023**: Fortran-lang contributors presented `fpm` at
  [PackagingCon][packagingcon], connecting the Fortran ecosystem with package
  management communities across other programming languages.
- **Celebrating 70 years of Fortran** (December 1, 2026): Hosted by the
  Institute of Computing for Climate Science (ICCS) at the Science and Industry
  Museum in Manchester, UK, featuring the first in-person Fortran index
  hackathon, a Fortran testing code clinic, a retrospective workshop with a
  keynote by Damian Rouson, lightning talks, and breakout discussions. Read more
  in the [follow-up blog post][fortran-birthday-2026].

[packagingcon]: https://packaging-con.org/
[fortran-birthday-2026]: https://fortran-lang.org/news/2026/12-21-Fortran-birthday/
