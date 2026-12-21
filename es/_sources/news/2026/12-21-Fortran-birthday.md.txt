---
category: blogpost
date: 2026-12-21
author: Joe Wallwork
...

# Reflections on the Fortran 70th birthday celebrations

*Joe Wallwork, Institute of Computing for Climate Science, University of
Cambridge, jw2423@cam.ac.uk*

This blog post recaps on the 70th birthday celebrations mentioned in a
[previous blogpost](https://fortran-lang.org/news/2026/09-15-Fortran-birthday/).
The event was hosted by the
[Institute of Computing for Climate Science (ICCS)][ICCS] at
the [Science and Industry Museum](https://www.scienceandindustrymuseum.org.uk/)
in Manchester, United Kingdom, on 1st December 2026, the day before
[Computing Insights UK (CIUK)][CIUK].

The event was made possible by the generous support of our sponsors, including
platinum sponsors [AMD](https://www.amd.com/en.html) and
[Dell Technologies](https://www.dell.com/en-uk), as well as bronze sponsors
[CAKE](https://www.cake.ac.uk/), [OpenMP](https://www.openmp.org/), and
[ICCS][ICCS].

![Birthday cake](https://www.cake.ac.uk/assets/images/Fortran_birthday_cake.jpg)
Birthday cake at the 'Celebrating 70 years of Fortran' event

## Morning events

The main workshop would be held in the afternoon, timed to allow US colleagues
to dial in remotely and in anticipation of [CIUK][CIUK] attendees extending
their stay in Manchester by a few hours to join. Two optional small meetings
were held in the morning: a Fortran testing code clinic and the first in-person
[Fortran index](https://fortran-index.github.io) hackathon.

The Fortran testing code clinic served two purposes: teaching attendees about
the [pFUnit](https://github.com/Goddard-Fortran-Ecosystem/pFUnit) unit testing
framework and allowing them to bring their own codes to get advice on setting up
testing. The session was led by Connor Aird, who wrote a blog post that mentions
more about the meeting
[on the CAKE website](https://www.cake.ac.uk/news/testing-teaching-and-talking-fortran/).

![In-person Fortran index hackathon](https://www.cake.ac.uk/assets/images/Fortran_index_in_person.jpg)
Ondřej Čertík and Andrew Brown getting stuck in during the Fortran index
hackathon

The Fortran index hackathon series (described in a
[previous blog post](https://fortran-lang.org/news/2026/01-23-Fortran-index-blogpost/))
focused on making improvements to the Fortran-lang
[package index](https://fortran-lang.org/packages/). We made great progress with
some long-standing tasks, including filtering/sorting packages (coming soon!),
CI automation, and closer integration with fpm. CI automation improvements
include a preview build for the
[webpage](https://github.com/fortran-lang/webpage) repo, which is now
automatically created once actions are approved by a maintainer. Regarding the
`fpm` improvements, since
[fpm:#1434](https://github.com/fortran-lang/fpm/pull/1434) `fpm` now has the
ability to find other packages. You can now run
```sh
$ fpm find <keyword>
```
to search the package index names and tags.


## Main workshop

The main workshop was held in the afternoon in the museum conference suite. It
took the form of a retrospective, looking back on the successes and failures of
the past 70 years, as well as looking forward to the what the future holds for
Fortran.

The workshop started with a keynote address from Damian Rouson, Lawrence
Berkeley National Laboratory. Damian motivated attendees by walking through the
significant developments from the past 70 years of Fortran standards and the
work behind them.

![Damian giving the keynote talk](https://www.cake.ac.uk/assets/images/Damian_Rouson.jpg)
Damian Rouson giving the keynote talk

Following the keynote address, there were four lightning talks on exciting
developments for attendees to consider using, as well as three lightning talks
on community initiatives that they could consider getting involved in. (See the
[event webpage][Event] for the full programme.)

The workshop concluded with a breakout discussion on five topics: Fortran
standards, language features, GPUs and HPC, community, and tooling. Some
interesting ideas that came up in the breakout session included:

- Could we set up a suite of benchmark applications suite that compiler vendors
  are required to support?
- Could we set up a joint user-vendor group that is beyond the standards
  committee?
- Could we develop an easy way to get 'homemade' solutions into the standard?
- Could we set up an interactive 'introduction to Fortran' training programme
  specifically for RSEs that covers working with legacy code?

In addition to the talks, there was plenty of opportunity for discussion and
some attendees contributed Fortran memorabilia to a temporary exhibit, including
some early Fortran standard documents, classic textbooks, and IBM machine pins.

## Evening drinks reception

The main workshop was followed by a drinks reception in the exhibition hall,
which included a demonstration of the 1940's experimental computer,
['Baby'](https://en.wikipedia.org/wiki/Manchester_Baby), and four poster
presentations. (Again, see the [event webpage][Event] for the full programme.)

![Workshop photo](https://fortran-index.github.io/fortran-index/media/birthday.jpg)
Workshop photo

[CIUK]: https://www.sc.stfc.ac.uk/ciuk-2026/
[ICCS]: https://iccs.cam.ac.uk/
[Event]: https://fortran-index.github.io/fortran-index/page/fortran_birthday.html
