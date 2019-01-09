# art

## Types
`Vertex = ref object
  position*: (float, float)
`
`Renderer = ref object
  rectBuffers: (GLuint, GLuint)
`


## Procedures
`proc initArt() {.raises: [Exception], tags: [RootEffect].}`
`proc rotatePoint(cx, cy, angle, px, py: float): (float, float) {.raises: [], tags: [].}`
`proc pushVertex(x, y: int | float | float32)`
`proc pushVertexRotated(x, y: int | float | float32; rotation = 0.0)`
`proc drawLine(x1, y1, x2, y2: int | float; thickness = 4.0)`
`proc drawCircle(x, y, radius: int | float; resolution = 360)`
`proc drawRect(x, y, width, height: int | float; rotation = 0.0; offsetX, offsetY = 0.0)`
`proc drawImageRegion(image: Image; region: Region; x, y, width, height: int | float;
                    rot = 0.0; depth = 0.0)`
`proc drawImage(image: Image; x, y, width, height: int | float; rot = 0.0; depth = 0.0)`
`proc drawImage(image: Image; x, y = 0.0) {.raises: [KeyError], tags: [].}`
`proc drawImage(image: Image; x, y = 0) {.raises: [KeyError], tags: [].}`
`proc drawLineRect(x, y, width, height: int | float; rotation = 0.0; thickness = 4.0)`
`proc setDrawColor(r, g, b = 1.0; a = 1.0) {.raises: [], tags: [].}`
`proc setDrawColor(c: Color) {.raises: [], tags: [].}`
`proc beginArt() {.raises: [Exception], tags: [RootEffect].}`
`proc flushArt() {.raises: [Exception, KeyError], tags: [RootEffect].}`


## Templates
`template useColor(r, g, b, a: float; body: untyped)`
