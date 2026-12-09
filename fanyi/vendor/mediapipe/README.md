# MediaPipe hand tracker (used for gesture control)

From the npm package `@mediapipe/tasks-vision` 1.2.3 (Apache License 2.0, see LICENSE; © Google LLC) and the
model `hand_landmarker.task` (float16, version 1) that MediaPipe publishes for it (Apache 2.0 too, per its model card).

Each file is kept compressed (`name.gz`); fanyi's own server sends it as `/vendor/mediapipe/name`.

| file | original | sha256 of the original |
|---|---|---|
| vision_bundle.mjs.gz | vision_bundle.mjs | fb0c02c296f44ce0cc324ba16bd646d8773eb4a7847db4019cc4d0430db7a9b5 |
| vision_wasm_internal.js.gz | wasm/vision_wasm_internal.js | 2aa5fd3fdd3d8208cd7587df0bb19fb6925c4ea16a76dd025aedc1f64d6a6309 |
| vision_wasm_internal.wasm.gz | wasm/vision_wasm_internal.wasm | 225bc06c0f51a9cf31fea0e9e0b0243e9e01fb5ef332cc1a7fa6656dbdfdaabf |
| hand_landmarker.task.gz | hand_landmarker.task | fbc2a30080c3c557093b5ddfc334698132eb341044ccee322ccf8bcf3607cde1 |

Changed by fanyi, in vision_bundle.mjs only:
- the usage report the library would send to Google every minute is switched off (`flush()` drops it): the camera
  picture and everything about it stay on the device;
- the source-map comment at the end is removed.
