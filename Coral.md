::: {#documentId .document}
::: {.container}
::: {.row}
::: {.three .columns}
::: {#global-links}
:::

::: {#searchInputDiv}
Search:
:::

<div>

Group by: Section Type

</div>

-   [Imports](#6){#56 .reference .reference-toplevel}
-   [Types](#7){#57 .reference .reference-toplevel}
    -   [Clock[]{.attachedType
        style="visibility:hidden"}](#Clock "Clock = object
          deltaTime*, framesPerSecond*, timer*: float
          ticks*: int64
          last: float"){.reference}
-   [Procs](#12){#62 .reference .reference-toplevel}
    -   [newClock[]{.attachedType
        style="visibility:hidden"}](#newClock%2C "newClock(): auto"){.reference}
    -   [update[Clock]{.attachedType
        style="visibility:hidden"}](#update%2CClock%2Cfloat "update(self: var Clock; now: float)"){.reference}
    -   [initGame[]{.attachedType
        style="visibility:hidden"}](#initGame%2Cint%2Cint%2Cstring "initGame(width, height: int; title: string; contextSettings = ContextSettings(
            majorVersion: 4, minorVersion: 5, core: true))"){.reference}
    -   [quitGame[]{.attachedType
        style="visibility:hidden"}](#quitGame%2C "quitGame()"){.reference}
    -   [updateGame[]{.attachedType
        style="visibility:hidden"}](#updateGame%2C "updateGame(): bool"){.reference}
-   [Templates](#18){#68 .reference .reference-toplevel}
    -   [Time[]{.attachedType
        style="visibility:hidden"}](#Time.t%2C "Time(): auto"){.reference}
    -   [gameLoop[]{.attachedType
        style="visibility:hidden"}](#gameLoop.t%2Cuntyped "gameLoop(body: untyped)"){.reference}
:::

::: {#content .nine .columns}
::: {#tocRoot}
:::

::: {#6 .section}
[Imports](#6){.toc-backref}
===========================

[platform](platform.html){.reference .external},
[input](input.html){.reference .external}
:::

::: {#7 .section}
[Types](#7){.toc-backref}
=========================

[]{#Clock}

    Clock = object
      deltaTime*, framesPerSecond*, timer*: float
      ticks*: int64
      last: float
:::

::: {#12 .section}
[Procs](#12){.toc-backref}
==========================

[]{#newClock,}

    proc newClock(): auto {...}{.raises: [], tags: [].}

[]{#update,Clock,float}

    proc update(self: var Clock; now: float) {...}{.raises: [], tags: [].}

[]{#initGame,int,int,string}

    proc initGame(width, height: int; title: string; contextSettings = ContextSettings(
        majorVersion: 4, minorVersion: 5, core: true)) {...}{.raises: [Exception],
        tags: [RootEffect].}

[]{#quitGame,}

    proc quitGame() {...}{.raises: [], tags: [].}

[]{#updateGame,}

    proc updateGame(): bool {...}{.raises: [], tags: [].}
:::

::: {#18 .section}
[Templates](#18){.toc-backref}
==============================

[]{#Time.t,}

    template Time(): auto

[]{#gameLoop.t,untyped}

    template gameLoop(body: untyped)
:::
:::
:::

::: {.row}
::: {.twelve-columns .footer}
[]{.nim-sprite}\
[Made with Nim. Generated: 2019-01-09 20:44:13 UTC]{.small}
:::
:::
:::
:::
