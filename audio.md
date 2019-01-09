# audio

## Types
`AudioMixer = ref object`
`Audio = ref object
  sound: Sound
  playbackPosForPause: float
`


## Procedures
`proc destroy() {.raises: [], tags: [].}`
`proc loadAudio(path: string): Audio {.raises: [Exception], tags: [RootEffect,
    TimeEffect, WriteIOEffect, ReadIOEffect].}`
`proc play(audio: Audio) {.raises: [], tags: [].}`
`proc stop(audio: Audio) {.raises: [], tags: [].}`
`proc destroy(audio: Audio) {.raises: [], tags: [].}`
`proc playing(audio: Audio): bool {.raises: [], tags: [].}`
`proc volume=(audio: Audio; v: float) {.raises: [], tags: [].}`
`proc volume(audio: Audio): auto {.raises: [], tags: [].}`
`proc paused(audio: Audio): bool {.raises: [], tags: [].}`
`proc pause(audio: Audio) {.raises: [Exception], tags: [RootEffect].}`
`proc resume(audio: Audio) {.raises: [Exception], tags: [RootEffect].}`
`proc paused=(audio: Audio; val: bool) {.raises: [Exception], tags: [RootEffect].}`
`proc togglePause(audio: Audio) {.raises: [Exception], tags: [RootEffect].}`
`proc looping(audio: Audio): bool {.raises: [], tags: [].}`
`proc looping=(audio: Audio; value: bool) {.raises: [], tags: [].}`
`proc duration(audio: Audio): float {.raises: [], tags: [].}`
`proc playing=(audio: Audio; value: bool) {.raises: [], tags: [].}`
`proc playbackPosition(audio: Audio): float {.raises: [], tags: [].}`
`proc playbackPosition=(audio: Audio; val: float) {.raises: [], tags: [].}`


## Templates
