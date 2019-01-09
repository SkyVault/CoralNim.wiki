# Coral

## Types
`Clock = object
  deltaTime*, framesPerSecond*, timer*: float
  ticks*: int64
  last: float
`


## Procedures
`proc newClock(): auto {.raises: [], tags: [].}`
`proc update(self: var Clock; now: float) {.raises: [], tags: [].}`
`proc initGame(width, height: int; title: string; contextSettings = ContextSettings(
    majorVersion: 4, minorVersion: 5, core: true)) {.raises: [Exception],
    tags: [RootEffect].}`
`proc quitGame() {.raises: [], tags: [].}`
`proc updateGame(): bool {.raises: [], tags: [].}`


## Templates
`template Time(): auto`
`template gameLoop(body: untyped)`
