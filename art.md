# art
## Types
```nim
##Represents a 2d vertice for the shapes we draw,
Vertex = ref object
  position*: (float, float
```
```nim
Renderer = ref object
  rectBuffers: (GLuint, GLuint
```

## Constants
```nim
VERTEX_SHADER = """#version 330 core
layout (location = 0) in vec2 Vertices;

out vec2 uvs;

uniform vec4 region = vec4(-1, -1, -1, -1);
uniform vec4 body; // x y w h
uniform vec2 transform = vec2(0, 0); // rot depth

uniform mat4 projection;

const mat2 mrot = mat2(1, 0, 0, 1);

void main(void) {
  uvs.x =     (region.x + (Vertices.x * region.z));
  uvs.y = 1 - (region.y + (Vertices.y * region.w));

  vec2 pos = vec2(0);

  if (transform.x != 0){
    float s = sin(-transform.x);
    float c = cos(-transform.x);

    mat2 rot = mat2(c, -s, s, c);
    pos = body.xy + (body.zw * (rot * Vertices.xy));
  } else {
    pos = body.xy + (body.zw * Vertices.xy);
  }

  gl_Position = projection * vec4(pos, 0.0, 1.0); 
}
"""
```
```nim
FRAGMENT_SHADER = """#version 330 core

in vec2 uvs;

out vec4 Result; 

uniform sampler2D image;

void main(void) {
  vec4 sample = texture(image, uvs);
  Result = sample;
//Result = vec4(1, 1, 1, 1);
}
"""
```
```nim
PRIM_VERTEX_SHADER = """#version 330 core
layout (location = 0) in vec3 Vertices;
layout (location = 1) in vec4 Colors;

out vec4 color;

uniform mat4 projection;

void main(void) {
  color = Colors;
  gl_Position = projection * vec4(Vertices, 1.0); 
}
"""
```
```nim
PRIM_FRAGMENT_SHADER = """#version 330 core
out vec4 Result; 

in vec4 color;

void main(void) {
  Result = color;
}
"""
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
