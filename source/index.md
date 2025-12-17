---
sd_hide_title: true
---

# The Fortran Programming Language

:::{div} sd-text-center sd-fs-3 sd-font-weight-bold sd-text-primary
Fortran <br> High-performance parallel programming language
:::

:::{div} sd-text-center sd-fs-4
{bdg-link-primary}`Get started <learn/>`
:::

:::{div} sd-fs-3 sd-font-weight-bold sd-text-primary
Why Fortran?
:::

Despite being thought by many outside the community to be an archaic (or dead) language, Fortran is very much alive. In fact, _because_ it is the oldest programming language in active use, it underpins multi-decadal computational efforts in Earth sciences, material sciences, engineering, physics and chemistry. 
> If you use electricity, fly in an aircraft, take medication, rely on weather forecasts or are defended by (the threat) of modern weapons, you depend on Fortran. 
> 
> -- <cite>[fortranfuture](https://fortranfuture.github.io)</cite>


:::{div} sd-fs-5 sd-font-weight-bold
What is Fortran used for?
:::

Fortran is mostly used in domains that adopted computation early--science and engineering. These include numerical weather and ocean prediction, computational fluid dynamics, applied math, statistics, and finance. Fortran is the dominant language of High Performance Computing and is used to [benchmark the fastest supercomputers in the world](https://top500.org/).

:::{div} sd-fs-5 sd-font-weight-bold
My boss gave me 2M lines of old Fortran, what should I do?
:::

Check out our [Quickstart guide](learn/os_setup/index) to help you get set up.

:::{div} sd-fs-5 sd-font-weight-bold
What is the status of Fortran?
:::

Fortran is mature and under active development.
The latest revision of the language is
[Fortran 2023](https://wg5-fortran.org/N2201-N2250/N2212.pdf).
For the latest published interpretations, see the
[Fortran 2023 Interpretation Document](https://go.lbl.gov/fortran-2023).
There are over a dozen open source and proprietary
[Fortran compilers](compilers).
Further, open source projects like the
[Standard Library](https://github.com/fortran-lang/stdlib)
and the [Fortran Package Manager](https://fpm.fortran-lang.org) are
under active development.


:::{div} sd-fs-5 sd-font-weight-bold
Should I use Fortran for my new project?
:::

If you're writing a program or a library to perform fast arithmetic computation over large numeric arrays, Fortran is the optimal tool for the job.


:::{div} sd-fs-3 sd-font-weight-bold sd-text-primary
Features
:::

:::{div} sd-fs-5 sd-font-weight-bold
High performance
:::

Fortran has been designed from the ground up for computationally intensive applications in science and engineering. Mature and battle-tested compilers and libraries allow you to write code that runs close to the metal, fast.

:::{div} sd-fs-5 sd-font-weight-bold
Statically and strongly typed
:::

Fortran is statically and strongly typed, which allows the compiler to catch many programming errors early on for you. This also allows the compiler to generate efficient binary code.

:::{div} sd-fs-5 sd-font-weight-bold
Easy to learn and use
:::

Fortran is a relatively small language that is surprisingly easy to learn and use. Expressing most mathematical and arithmetic operations over large arrays is as simple as writing them as equations on a whiteboard.

:::{div} sd-fs-5 sd-font-weight-bold
Versatile
:::

Fortran allows you to write code in a style that best fits your problem: imperative, procedural, array-oriented, object-oriented, or functional.

:::{div} sd-fs-5 sd-font-weight-bold
Built-in parallelism
:::

Fortran directly supports parallel programming with its intuitive array-like syntax to communicate data between CPUs. You can run almost the same code on a single CPU, on a shared-memory multicore system, or on a distributed-memory HPC or cloud-based system. Coarrays, teams, events, and collective subroutines allow you to express different parallel programming patterns that best fit your problem at hand.

:::{div} sd-fs-5 sd-font-weight-bold
Interoperable
:::

Fortran's standardized C interoperability enables seamless integration into multi-language projects, enabling the optimization of performance-critical components.


<div class="index_joinus_mobile">
<h3><p style="color:#734f96;">Join us!</p> </h3>
<h4> <i class="fas fa-envelope-open-text"></i> Mailing list</h4>
<p>Subscribe to our <a href="https://groups.io/g/fortran-lang" target="_blank">mailing list</a>
to discuss anything Fortran related, announce Fortran projects, discuss development
of core fortran-lang.org projects (stdlib, fpm), and get
the latest news.
</p>
<h4><i class="fab fa-discourse"></i> Discourse</h4>
<p>
Join the discussion about all things Fortran on the
<a href="https://fortran-lang.discourse.group" target="_blank">fortran-lang discourse.</a>
</p>
<h4><i class="fab fa-x-twitter"></i> X</h4>
<a href="https://x.com/fortranlang" class="twitter-follow-button" data-show-count="true"
data-size="large">@fortranlang</a>
<script async src="https://platform.twitter.com/widgets.js" charset="utf-8"></script>
<h4><i class="fas fa-rss"></i> RSS feed</h4>
<p>RSS clients can follow the <a href="news/atom.xml" target="_blank">RSS feed</a>.</p>
<h4><i class="fab fa-github"></i> Open source</h4>
<p>
Contribute code, report bugs and request features at
<a href="https://github.com/fortran-lang" target="_blank">GitHub</a>.
</p>
</div>

:::{div} sd-fs-3 sd-font-weight-bold sd-text-primary
Make Fortran better
:::

:::::{grid} 2

::::{grid-item-card}
:columns: 6

:::{div} sd-fs-5 sd-font-weight-bold
Write proposals
:::

Have an idea about how to improve the language? You can write new proposals or contribute to existing proposals to the Fortran Standard Committee on
[GitHub](https://github.com/j3-fortran/fortran_proposals).

::::
::::{grid-item-card}
:columns: 6

:::{div} sd-fs-5 sd-font-weight-bold
Develop tools
:::

You can also help make Fortran better by contributing to its suite of tools, such as [Standard Library](https://github.com/fortran-lang/stdlib), [Package Manager](https://github.com/fortran-lang/fpm), [this website](https://github.com/fortran-lang/webpage).

::::
:::::

:::::{grid} 2
::::{grid-item-card}
:columns: 12

:::{div} sd-fs-5 sd-font-weight-bold
Write Fortran software
:::

Or just write Fortran software for your research, business, or schoolwork. You can learn how to [get started here](learn).

::::
:::::

:::{toctree}
:hidden:

Play <https://dev.lfortran.org/>
learn
compilers
packages
community
roadmap
news
history

:::
