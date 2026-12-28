import { useEffect, useRef } from 'react';
import * as T from 'three';

export default function NeuralScene() {
  const host = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const el = host.current!;
    let gl: T.WebGLRenderer;
    try { gl = new T.WebGLRenderer({ antialias: true, alpha: true }); }
    catch { el.classList.add('fallback'); return; }
    el.appendChild(gl.domElement);
    const scene = new T.Scene(), cam = new T.PerspectiveCamera(55, 1, .1, 60);
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const mat = (color: number, opacity: number) =>
      new T.LineBasicMaterial({ color, opacity, transparent: true, blending: T.AdditiveBlending, depthWrite: false });
    const dots = (color: number, size: number) =>
      new T.PointsMaterial({ color, size, transparent: true, blending: T.AdditiveBlending, depthWrite: false });

    // Background: drifting nodes, links rebuilt as distances change
    const N = innerWidth < 700 ? 60 : 130, pos = new Float32Array(N * 3);
    const vel = Array.from({ length: N * 3 }, () => (Math.random() - .5) * .006);
    for (let i = 0; i < N * 3; i++) pos[i] = (Math.random() - .5) * [26, 15, 10][i % 3];
    const pg = new T.BufferGeometry(); pg.setAttribute('position', new T.BufferAttribute(pos, 3));
    const links = new Float32Array(N * N * 3), lg = new T.BufferGeometry();
    lg.setAttribute('position', new T.BufferAttribute(links, 3));
    const lines = new T.LineSegments(lg, mat(0x2f7dff, .2)); lines.frustumCulled = false;
    scene.add(new T.Points(pg, dots(0x00e5ff, .06)), lines);

    // Centre piece: layered shells, orbit rings, travelling signals
    const orb = new T.Group(); scene.add(orb);
    const shells = [[2.3, 2, 0x00e5ff, .25], [1.55, 1, 0x8b5cf6, .5], [.8, 0, 0x2f7dff, .7]].map(([r, d, c, o]) => {
      const g = new T.IcosahedronGeometry(r, d), s = new T.Group();
      s.add(new T.LineSegments(new T.WireframeGeometry(g), mat(c, o)), new T.Points(g, dots(c, .09)));
      orb.add(s); return s;
    });
    const rings = [[3, 1.2, .3], [3.3, -1, -.5]].map(([r, x, y]) => {
      const ring = new T.Group(); ring.rotation.set(x, y, 0);
      const path = new T.BufferGeometry().setFromPoints(
        Array.from({ length: 96 }, (_, i) => new T.Vector3(Math.cos(i / 96 * 6.283) * r, Math.sin(i / 96 * 6.283) * r, 0)));
      const pulse = new T.Mesh(new T.SphereGeometry(.07), new T.MeshBasicMaterial({ color: 0x9ff6ff }));
      ring.add(new T.LineLoop(path, mat(0x2f7dff, .35)), pulse); orb.add(ring);
      return { pulse, r };
    });

    let mx = 0, my = 0, raf = 0;
    const draw = (ms: number) => {
      const t = ms / 1000, wide = el.clientWidth > 900, p = Math.min(scrollY / innerHeight, 1);
      let k = 0;
      for (let i = 0; i < N * 3; i++) {
        pos[i] += vel[i];
        if (Math.abs(pos[i]) > [13, 7.5, 5][i % 3]) vel[i] *= -1;
      }
      for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) {
        const a = i * 3, b = j * 3;
        if (Math.hypot(pos[a] - pos[b], pos[a+1] - pos[b+1], pos[a+2] - pos[b+2]) < 2.8) {
          links.set(pos.subarray(a, a + 3), k); links.set(pos.subarray(b, b + 3), k + 3); k += 6;
        }
      }
      lg.setDrawRange(0, k / 3);
      pg.attributes.position.needsUpdate = lg.attributes.position.needsUpdate = true;
      shells.forEach((s, i) => s.rotation.set(t * .05 * (i + 1), t * .12 * (i % 2 ? -1 : 1), 0));
      rings.forEach(({ pulse, r }, i) => pulse.position.set(Math.cos(t * (.8 + i * .4)) * r, Math.sin(t * (.8 + i * .4)) * r, 0));
      orb.position.set(wide ? 4.3 * (1 - p) : 0, wide ? 0 : 2, -p * 5);
      orb.scale.setScalar(wide ? 1 : .65);
      cam.position.x += (mx - cam.position.x) * .03;
      cam.position.y += (-my - cam.position.y) * .03;
      cam.position.z = 10; cam.lookAt(0, 0, 0);
      gl.render(scene, cam);
    };
    const loop = (ms: number) => { draw(ms); raf = requestAnimationFrame(loop); };
    const size = () => {
      gl.setPixelRatio(Math.min(devicePixelRatio, 1.5)); gl.setSize(el.clientWidth, el.clientHeight);
      cam.aspect = el.clientWidth / el.clientHeight; cam.updateProjectionMatrix(); if (still) draw(0);
    };
    const move = (e: PointerEvent) => { if (!still) { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; } };
    addEventListener('resize', size); addEventListener('pointermove', move); size();
    if (!still) raf = requestAnimationFrame(loop);
    return () => {
      cancelAnimationFrame(raf); removeEventListener('resize', size); removeEventListener('pointermove', move);
      gl.dispose(); gl.domElement.remove();
    };
  }, []);
  return <div ref={host} className="scene" aria-hidden="true" />;
}
