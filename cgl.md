# cgl
## Types
```nim
Color = object
  r*, g*, b*, a*: floa
```
```nim
Image = object
  id: GLuint
  width, height: int
  format: Forma
```
```nim
Filter = enum
  Linear, Nearest
```
```nim
Format = enum
  fmtGray = 1, fmtGrayAlpha = 2, fmtRgb = 3, fmtRgba = 4
```
```nim
Region = object
  x, y, width, height: in
```

## Constants

## Procedures
```nim
proc newColor(r, g, b, a = 1.0): auto {.noSideEffect, raises: [], tags: [].}
```
```nim
proc colorFromHex(hex: string): Color {.raises: [ValueError], tags: [].}
```
```nim
proc randomColor(): Color {.raises: [], tags: [].}
```
```nim
proc newRegion(x, y, width, height: int): auto {.raises: [], tags: [].}
```
```nim
proc loadImage(path: string; filter = Nearest): Image {.raises: [Exception],
    tags: [ReadDirEffect, RootEffect].}
```
```nim
proc bindImage(image: Image) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc unBindImage(image: Image) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc newVertexArray(shouldBind = true): GLuint {.raises: [Exception],
    tags: [RootEffect].}
```
```nim
proc bindVertexArray(buffer: GLuint) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc unBindVertexArray() {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc newVertexBufferObject[T](btype: GLenum; dimensions: uint32; attrib: uint32;
                             data: var seq[T]; dynamic = false): GLuint
```
```nim
proc newElementBuffer[T](indices: var seq[T]): GLuint
```
```nim
proc bindElementBuffer(id: GLuint) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc unBindElementBuffer() {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc bindVertexBufferObject(id: GLuint; btype: GLenum) {.raises: [Exception],
    tags: [RootEffect].}
```
```nim
proc unBindVertexBufferObject(btype: GLenum) {.raises: [Exception],
    tags: [RootEffect].}
```
```nim
proc loadShaderFromString(stype: GLenum; code: string): GLuint {.raises: [Exception],
    tags: [RootEffect].}
```
```nim
proc newShaderProgram(vertex = 0.GLuint; fragment = 0.GLuint; geometry = 0.GLuint): GLuint {.
    raises: [Exception], tags: [RootEffect].}
```
```nim
proc bindShaderProgram(prog: GLuint) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc unBindShaderProgram() {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc getUniformLoc(prog: GLuint; id: string): auto {.raises: [Exception],
    tags: [RootEffect].}
```
```nim
proc setUniform(id: GLint; i: int) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc setUniform(id: GLint; b: bool) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc setUniform(id: GLint; f: float) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc setUniform(id: GLint; x, y: float) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc setUniform(id: GLint; x, y, z: float) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc setUniform(id: GLint; x, y, z, w: float) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc setUniform(id: GLint; v3: Vec3) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc setUniform(id: GLint; v3: Vec3; w: float) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc setUniform(id: GLint; m: var array[16, float32]) {.raises: [Exception],
    tags: [RootEffect].}
```
```nim
proc setUniform(id: GLint; m: var Mat4) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc clearColorBuffer(clearColor = (0.0, 0.0, 0.0, 1.0)) {.raises: [Exception],
    tags: [RootEffect].}
```
```nim
proc clearDepthBuffer(clearColor = (0.0, 0.0, 0.0, 1.0)) {.raises: [Exception],
    tags: [RootEffect].}
```
```nim
proc clearStencilBuffer(clearColor = (0.0, 0.0, 0.0, 1.0)) {.raises: [Exception],
    tags: [RootEffect].}
```
```nim
proc clearColorAndDepthBuffers(clearColor = (0.0, 0.0, 0.0, 1.0)) {.
    raises: [Exception], tags: [RootEffect].}
```
```nim
proc clearColorDepthAndStencilBuffers(clearColor = (0.0, 0.0, 0.0, 1.0)) {.
    raises: [Exception], tags: [RootEffect].}
```

## Templates
```nim
template Red(): untyped
```
```nim
template Green(): untyped
```
```nim
template Blue(): untyped
```
```nim
template White(): untyped
```
```nim
template Black(): untyped
```
```nim
template DarkGray(): untyped
```
```nim
template LightGray(): untyped
```
```nim
template Gray(): untyped
```
```nim
template Transperent(): untyped
```
```nim
template TransperentBlack(): untyped
```
```nim
template P8_Black(): untyped
```
```nim
template P8_DarkBlue(): untyped
```
```nim
template P8_DarkPurple(): untyped
```
```nim
template P8_DarkGreen(): untyped
```
```nim
template P8_Brown(): untyped
```
```nim
template P8_DarkGray(): untyped
```
```nim
template P8_LightGray(): untyped
```
```nim
template P8_White(): untyped
```
```nim
template P8_Red(): untyped
```
```nim
template P8_Orange(): untyped
```
```nim
template P8_Yellow(): untyped
```
```nim
template P8_Green(): untyped
```
```nim
template P8_Blue(): untyped
```
```nim
template P8_Indigo(): untyped
```
```nim
template P8_Pink(): untyped
```
```nim
template P8_Peach(): untyped
```
```nim
template width(self: Image): auto
```
```nim
template height(self: Image): auto
```
```nim
template id(self: Image): auto
```
```nim
template useImage(image: Image; body: untyped)
```
```nim
template useVertexArray(buffer: GLuint; body: untyped)
```
```nim
template useElementBuffer(id: GLuint; body: untyped)
```
```nim
template useVertexBufferObject(id: GLuint; btype: GLenum; body: untyped)
```
```nim
template useShaderProgram(prog: GLuint; body: untyped)
```
```nim
template `%`(prog: GLuint; id: string): GLint
```
