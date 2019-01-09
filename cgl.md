# cgl

## Types
Color = object
  r*, g*, b*, a*: float

Image = object
  id: GLuint
  width, height: int
  format: Format

Filter = enum
  Linear, Nearest
Format = enum
  fmtGray = 1, fmtGrayAlpha = 2, fmtRgb = 3, fmtRgba = 4
Region = object
  x, y, width, height: int



## Procs


## Templates
