// Optional Three.js adapter. The caller owns the scene, world matrices and clock.
// Ordinary script, no dependencies or uploads. Input points are world-space Vector3 objects.
(function (scope) {
  'use strict';
  function detail(pixels, current, enter, leave) {
    if (![pixels, enter, leave].every(Number.isFinite) || pixels < 0 || leave < 0 || enter <= leave) {
      throw new RangeError('Expected pixels >= 0 and enter > leave >= 0');
    }
    return current ? pixels > leave : pixels >= enter;
  }
  function project(camera, point) {
    const v = point.clone().applyMatrix4(camera.matrixWorldInverse);
    if (camera.isPerspectiveCamera && v.z >= 0) throw new RangeError('Subject reaches the eye plane');
    v.applyMatrix4(camera.projectionMatrix);
    if (![v.x,v.y,v.z].every(Number.isFinite)) throw new RangeError('Invalid projection');
    return v;
  }
  function sample(time, camera, points, opts = {}) {
    if (!Number.isFinite(time) || !points || !points.length) throw new TypeError('Supply time and subject points');
    const first = points[0], lo = first.clone(), hi = first.clone();
    let left = Infinity, top = Infinity, right = -Infinity, bottom = -Infinity;
    for (const p of points) {
      lo.min(p); hi.max(p);
      const v = project(camera, p);
      const x = (v.x + 1) / 2, y = (1 - v.y) / 2;
      left = Math.min(left, x); top = Math.min(top, y);
      right = Math.max(right, x); bottom = Math.max(bottom, y);
    }
    const eye = first.clone().setFromMatrixPosition(camera.matrixWorld);
    const center = lo.add(hi).multiplyScalar(0.5);
    const frame = {time,eye:eye.toArray(),range:eye.distanceTo(center),bounds:[left,top,right,bottom]};
    if (opts.light) {
      if (!['gl', 'gpu'].includes(opts.clipZ) || !opts.shadowPoints || !opts.shadowPoints.length) {
        throw new TypeError('Provide clipZ and world positions including projected shadows');
      }
      let peak = 0;
      for (const group of [points,opts.shadowPoints]) {
        for (const p of group) {
          const v = project(opts.light, p);
          const z = opts.clipZ === 'gpu' ? v.z * 2 - 1 : v.z;
          peak = Math.max(peak,Math.abs(v.x),Math.abs(v.y),Math.abs(z));
        }
      }
      frame.shadow = peak;
    }
    return frame;
  }
  function save(frames) {
    if (!Array.isArray(frames) || !frames.length) throw new Error('No frames to save');
    const url = URL.createObjectURL(new Blob([JSON.stringify(frames)],{type:'application/json'}));
    const a = document.createElement('a');
    a.download = 'frames.json'; a.href = url; a.click();
    setTimeout(() => URL.revokeObjectURL(url), 15000);
  }
  scope.ShowroomShots = Object.freeze({detail,sample,save});
})(globalThis);
