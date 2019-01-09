# platform
## Types
```nim
ContextSettings = object
  minorVersion*, majorVersion*: int
  core*: boo
```

## Constants

## Procedures
```nim
proc glfwSetWindowSize(window: GLFWWindow; width: int32; height: int32) {.cdecl,
    importc: "glfwSetWindowSize".}
```
```nim
proc newWindow(size: (int, int); title = ""; contextSettings = ContextSettings(
    minorVersion: 3, majorVersion: 3, core: true)) {.raises: [Exception],
    tags: [RootEffect].}
```
```nim
proc shouldClose(window: GLFWWindow): bool {.raises: [], tags: [].}
```
```nim
proc size=(window: GLFWWindow; size: (int, int)) {.raises: [], tags: [].}
```
```nim
proc size(window: GLFWWindow): (int, int) {.raises: [], tags: [].}
```
```nim
proc title=(window: GLFWWindow; title: string) {.raises: [], tags: [].}
```
```nim
proc title(window: GLFWWindow): string {.raises: [], tags: [].}
```
```nim
proc getTime(): float {.raises: [], tags: [].}
```
```nim
proc update() {.raises: [], tags: [].}
```

## Templates
```nim
template Window(): auto
```
