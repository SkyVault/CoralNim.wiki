# cgl

## Types
`Color = object
  r*, g*, b*, a*: float
`
`Image = object
  id: GLuint
  width, height: int
  format: Format
`
`Filter = enum
  Linear, Nearest`
`Format = enum
  fmtGray = 1, fmtGrayAlpha = 2, fmtRgb = 3, fmtRgba = 4`
`Region = object
  x, y, width, height: int
`


## Procedures
`proc newColor(r, g, b, a = 1.0): auto {.noSideEffect, raises: [], tags: [].}`
`proc colorFromHex(hex: string): Color {.raises: [ValueError], tags: [].}`
`proc randomColor(): Color {.raises: [], tags: [].}`
`proc newRegion(x, y, width, height: int): auto {.raises: [], tags: [].}`
`proc loadImage(path: string; filter = Nearest): Image {.raises: [Exception],
    tags: [ReadDirEffect, RootEffect].}`
`proc bindImage(image: Image) {.raises: [Exception], tags: [RootEffect].}`
`proc unBindImage(image: Image) {.raises: [Exception], tags: [RootEffect].}`
`proc newVertexArray(shouldBind = true): GLuint {.raises: [Exception],
    tags: [RootEffect].}`
`proc bindVertexArray(buffer: GLuint) {.raises: [Exception], tags: [RootEffect].}`
`proc unBindVertexArray() {.raises: [Exception], tags: [RootEffect].}`
`proc newVertexBufferObject[T](btype: GLenum; dimensions: uint32; attrib: uint32;
                             data: var seq[T]; dynamic = false): GLuint`
`proc newElementBuffer[T](indices: var seq[T]): GLuint`
`proc bindElementBuffer(id: GLuint) {.raises: [Exception], tags: [RootEffect].}`
`proc unBindElementBuffer() {.raises: [Exception], tags: [RootEffect].}`
`proc bindVertexBufferObject(id: GLuint; btype: GLenum) {.raises: [Exception],
    tags: [RootEffect].}`
`proc unBindVertexBufferObject(btype: GLenum) {.raises: [Exception],
    tags: [RootEffect].}`
`proc loadShaderFromString(stype: GLenum; code: string): GLuint {.raises: [Exception],
    tags: [RootEffect].}`
`proc newShaderProgram(vertex = 0.GLuint; fragment = 0.GLuint; geometry = 0.GLuint): GLuint {.
    raises: [Exception], tags: [RootEffect].}`
`proc bindShaderProgram(prog: GLuint) {.raises: [Exception], tags: [RootEffect].}`
`proc unBindShaderProgram() {.raises: [Exception], tags: [RootEffect].}`
`proc getUniformLoc(prog: GLuint; id: string): auto {.raises: [Exception],
    tags: [RootEffect].}`
`proc setUniform(id: GLint; i: int) {.raises: [Exception], tags: [RootEffect].}`
`proc setUniform(id: GLint; b: bool) {.raises: [Exception], tags: [RootEffect].}`
`proc setUniform(id: GLint; f: float) {.raises: [Exception], tags: [RootEffect].}`
`proc setUniform(id: GLint; x, y: float) {.raises: [Exception], tags: [RootEffect].}`
`proc setUniform(id: GLint; x, y, z: float) {.raises: [Exception], tags: [RootEffect].}`
`proc setUniform(id: GLint; x, y, z, w: float) {.raises: [Exception], tags: [RootEffect].}`
`proc setUniform(id: GLint; v3: Vec3) {.raises: [Exception], tags: [RootEffect].}`
`proc setUniform(id: GLint; v3: Vec3; w: float) {.raises: [Exception], tags: [RootEffect].}`
`proc setUniform(id: GLint; m: var array[16, float32]) {.raises: [Exception],
    tags: [RootEffect].}`
`proc setUniform(id: GLint; m: var Mat4) {.raises: [Exception], tags: [RootEffect].}`
`proc clearColorBuffer(clearColor = (0.0, 0.0, 0.0, 1.0)) {.raises: [Exception],
    tags: [RootEffect].}`
`proc clearDepthBuffer(clearColor = (0.0, 0.0, 0.0, 1.0)) {.raises: [Exception],
    tags: [RootEffect].}`
`proc clearStencilBuffer(clearColor = (0.0, 0.0, 0.0, 1.0)) {.raises: [Exception],
    tags: [RootEffect].}`
`proc clearColorAndDepthBuffers(clearColor = (0.0, 0.0, 0.0, 1.0)) {.
    raises: [Exception], tags: [RootEffect].}`
`proc clearColorDepthAndStencilBuffers(clearColor = (0.0, 0.0, 0.0, 1.0)) {.
    raises: [Exception], tags: [RootEffect].}`


## Templates
`template Red(): untyped`
`template Green(): untyped`
`template Blue(): untyped`
`template White(): untyped`
`template Black(): untyped`
`template DarkGray(): untyped`
`template LightGray(): untyped`
`template Gray(): untyped`
`template Transperent(): untyped`
`template TransperentBlack(): untyped`
`template P8_Black(): untyped`
`template P8_DarkBlue(): untyped`
`template P8_DarkPurple(): untyped`
`template P8_DarkGreen(): untyped`
`template P8_Brown(): untyped`
`template P8_DarkGray(): untyped`
`template P8_LightGray(): untyped`
`template P8_White(): untyped`
`template P8_Red(): untyped`
`template P8_Orange(): untyped`
`template P8_Yellow(): untyped`
`template P8_Green(): untyped`
`template P8_Blue(): untyped`
`template P8_Indigo(): untyped`
`template P8_Pink(): untyped`
`template P8_Peach(): untyped`
`template width(self: Image): auto`
`template height(self: Image): auto`
`template id(self: Image): auto`
`template useImage(image: Image; body: untyped)`
`template useVertexArray(buffer: GLuint; body: untyped)`
`template useElementBuffer(id: GLuint; body: untyped)`
`template useVertexBufferObject(id: GLuint; btype: GLenum; body: untyped)`
`template useShaderProgram(prog: GLuint; body: untyped)`
`template `%`(prog: GLuint; id: string): GLint`
