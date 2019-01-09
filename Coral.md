# Coral
## Types
```nim
Clock = object
  deltaTime*, framesPerSecond*, timer*: float
  ticks*: int64
  last: floa
```

## Constants

## Procedures
```nim
proc newClock(): auto {.raises: [], tags: [].}
```
```nim
proc update(self: var Clock; now: float) {.raises: [], tags: [].}
```
```nim
proc initGame(width, height: int; title: string; contextSettings = ContextSettings(
    majorVersion: 4, minorVersion: 5, core: true)) {.raises: [Exception],
    tags: [RootEffect].}
```
```nim
proc quitGame() {.raises: [], tags: [].}
```
```nim
proc updateGame(): bool {.raises: [], tags: [].}
```

## Templates
```nim
template Time(): auto
```
```nim
template gameLoop(body: untyped)
```
