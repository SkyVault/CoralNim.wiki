# audio
## Types
```nim
AudioMixer = ref object
```
```nim
Audio = ref object
  sound: Sound
  playbackPosForPause: floa
```

## Constants

## Procedures
```nim
proc destroy() {.raises: [], tags: [].}
```
```nim
proc loadAudio(path: string): Audio {.raises: [Exception], tags: [RootEffect,
    TimeEffect, WriteIOEffect, ReadIOEffect].}
```
```nim
proc play(audio: Audio) {.raises: [], tags: [].}
```
```nim
proc stop(audio: Audio) {.raises: [], tags: [].}
```
```nim
proc destroy(audio: Audio) {.raises: [], tags: [].}
```
```nim
proc playing(audio: Audio): bool {.raises: [], tags: [].}
```
```nim
proc volume=(audio: Audio; v: float) {.raises: [], tags: [].}
```
```nim
proc volume(audio: Audio): auto {.raises: [], tags: [].}
```
```nim
proc paused(audio: Audio): bool {.raises: [], tags: [].}
```
```nim
proc pause(audio: Audio) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc resume(audio: Audio) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc paused=(audio: Audio; val: bool) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc togglePause(audio: Audio) {.raises: [Exception], tags: [RootEffect].}
```
```nim
proc looping(audio: Audio): bool {.raises: [], tags: [].}
```
```nim
proc looping=(audio: Audio; value: bool) {.raises: [], tags: [].}
```
```nim
proc duration(audio: Audio): float {.raises: [], tags: [].}
```
```nim
proc playing=(audio: Audio; value: bool) {.raises: [], tags: [].}
```
```nim
proc playbackPosition(audio: Audio): float {.raises: [], tags: [].}
```
```nim
proc playbackPosition=(audio: Audio; val: float) {.raises: [], tags: [].}
```

## Templates
