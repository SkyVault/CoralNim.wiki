# platform

## Types
`ContextSettings = object
  minorVersion*, majorVersion*: int
  core*: bool
`


## Procedures
`proc glfwSetWindowSize(window: GLFWWindow; width: int32; height: int32) {.cdecl,
    importc: "glfwSetWindowSize".}`
`proc newWindow(size: (int, int); title = ""; contextSettings = ContextSettings(
    minorVersion: 3, majorVersion: 3, core: true)) {.raises: [Exception],
    tags: [RootEffect].}`
`proc shouldClose(window: GLFWWindow): bool {.raises: [], tags: [].}`
`proc size=(window: GLFWWindow; size: (int, int)) {.raises: [], tags: [].}`
`proc size(window: GLFWWindow): (int, int) {.raises: [], tags: [].}`
`proc title=(window: GLFWWindow; title: string) {.raises: [], tags: [].}`
`proc title(window: GLFWWindow): string {.raises: [], tags: [].}`
`proc getTime(): float {.raises: [], tags: [].}`
`proc update() {.raises: [], tags: [].}`


## Templates
`template Window(): auto`
