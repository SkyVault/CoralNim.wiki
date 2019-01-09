# maths

## Types
Vec3 = ref object
  x*, y*, z*: float32

Vec2 = ref object
  x*, y*: float32

Mat4 = object {.union.}
  m*: array[16, float32]
  a*: Mat4Arr

Mat3 = object {.union.}
  m*: array[9, float32]
  a*: Mat3Arr

Mat2 = object {.union.}
  m*: array[4, float32]
  a*: Mat2Arr



## Procs


## Templates
