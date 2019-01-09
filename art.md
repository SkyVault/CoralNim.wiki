# art

## Types
Represents a 2d vertice for the shapes we draw,
```nim
Vertex = ref object
  position*: (float, float)

```
```nim
Renderer = ref object
  rectBuffers: (GLuint, GLuint)

```


## Procedures
```nim
proc initArt() {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc rotatePoint(cx, cy, angle, px, py: float): (float, float) {.raises: [], tags: [].}
```
```nim
proc pushVertex(x, y: int | float | float32)
```
```nim
proc pushVertexRotated(x, y: int | float | float32; rotation = 0.0)
```
```nim
proc drawLine(x1, y1, x2, y2: int | float; thickness = 4.0)
```
```nim
proc drawCircle(x, y, radius: int | float; resolution = 360)
```
```nim
proc drawRect(x, y, width, height: int | float; rotation = 0.0; offsetX, offsetY = 0.0)
```
```nim
proc drawImageRegion(image: Image; region: Region; x, y, width, height: int | float;
                    rot = 0.0; depth = 0.0)
```
```nim
proc drawImage(image: Image; x, y, width, height: int | float; rot = 0.0; depth = 0.0)
```
```nim
proc drawImage(image: Image; x, y = 0.0) {.raises: [KeyError], tags: [].}
```
```nim
proc drawImage(image: Image; x, y = 0) {.raises: [KeyError], tags: [].}
```
```nim
proc drawLineRect(x, y, width, height: int | float; rotation = 0.0; thickness = 4.0)
```
```nim
proc setDrawColor(r, g, b = 1.0; a = 1.0) {.raises: [], tags: [].}
```
```nim
proc setDrawColor(c: Color) {.raises: [], tags: [].}
```
```nim
proc beginArt() {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc flushArt() {.raises: [Exception, KeyError], tags: [RootEffect].}
```


## Templates
```nim
template useColor(r, g, b, a: float; body: untyped)
```
