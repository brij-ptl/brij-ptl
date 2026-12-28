import { useEffect, useRef, useState } from 'react';
import * as T from 'three';

export default function NeuralScene() {
  const host = useRef<HTMLDivElement>(null);
  const [fallback, setFallback] = useState(false);

  useEffect(() => {
    const el = host.current;
    if (!el) return;

    let gl: T.WebGLRenderer;
    try {
      gl = new T.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
    } catch {
      setFallback(true);
      return;
    }

    el.appendChild(gl.domElement);

    const scene = new T.Scene();
    const cam = new T.PerspectiveCamera(55, 1, 0.1, 80);
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const isMobile = innerWidth < 768;

    const disposables: Array<{ dispose: () => void }> = [];
    const track = <X extends { dispose: () => void }>(item: X): X => {
      disposables.push(item);
      return item;
    };

    const lineMat = (color: number, opacity: number) =>
      track(
        new T.LineBasicMaterial({
          color,
          opacity,
          transparent: true,
          blending: T.AdditiveBlending,
          depthWrite: false,
        }),
      );

    const pointMat = (color: number, size: number, opacity = 0.9) =>
      track(
        new T.PointsMaterial({
          color,
          size,
          opacity,
          transparent: true,
          blending: T.AdditiveBlending,
          depthWrite: false,
        }),
      );

    // 1. Ambient floating particles for atmospheric depth
    const starCount = isMobile ? 140 : 280;
    const starPos = new Float32Array(starCount * 3);
    for (let i = 0; i < starCount; i++) {
      starPos[i * 3] = (Math.random() - 0.5) * 40;
      starPos[i * 3 + 1] = (Math.random() - 0.5) * 26;
      starPos[i * 3 + 2] = (Math.random() - 0.5) * 22 - 4;
    }
    const starGeo = track(new T.BufferGeometry());
    starGeo.setAttribute('position', new T.BufferAttribute(starPos, 3));
    const stars = new T.Points(starGeo, pointMat(0x7c8cff, 0.045, 0.55));
    scene.add(stars);

    // 2. Dynamic neural network field: drifting nodes + live connection lines
    const N = isMobile ? 52 : 115;
    const pos = new Float32Array(N * 3);
    const vel = Array.from({ length: N * 3 }, () => (Math.random() - 0.5) * 0.0055);
    const bounds = [14, 8, 6];
    for (let i = 0; i < N * 3; i++) {
      pos[i] = (Math.random() - 0.5) * bounds[i % 3] * 2;
    }

    const pg = track(new T.BufferGeometry());
    pg.setAttribute('position', new T.BufferAttribute(pos, 3));
    const links = new Float32Array(N * N * 3);
    const lg = track(new T.BufferGeometry());
    lg.setAttribute('position', new T.BufferAttribute(links, 3));

    const networkNodes = new T.Points(pg, pointMat(0x00e5ff, 0.075, 0.85));
    const lines = new T.LineSegments(lg, lineMat(0x2f7dff, 0.19));
    lines.frustumCulled = false;
    scene.add(networkNodes, lines);

    // 3. Central 3D neural sphere: layered shells, nodes, and orbital pulses
    const orb = new T.Group();
    scene.add(orb);

    const shellSpecs: Array<[number, number, number, number, number]> = [
      [2.35, 2, 0x00e5ff, 0.24, 0.09],
      [1.58, 1, 0x8b5cf6, 0.45, 0.1],
      [0.82, 0, 0x3b82f6, 0.65, 0.11],
    ];

    const shells = shellSpecs.map(([r, detail, color, opacity, dotSize]) => {
      const geo = track(new T.IcosahedronGeometry(r, detail));
      const wireGeo = track(new T.WireframeGeometry(geo));
      const group = new T.Group();
      group.add(
        new T.LineSegments(wireGeo, lineMat(color, opacity)),
        new T.Points(geo, pointMat(color, dotSize, 0.92)),
      );
      orb.add(group);
      return group;
    });

    // Subtle inner core glow sphere
    const coreGeo = track(new T.SphereGeometry(0.45, 20, 20));
    const coreMat = track(
      new T.MeshBasicMaterial({
        color: 0x00e5ff,
        transparent: true,
        opacity: 0.08,
        blending: T.AdditiveBlending,
        depthWrite: false,
      }),
    );
    orb.add(new T.Mesh(coreGeo, coreMat));

    const ringSpecs: Array<[number, number, number, number]> = [
      [3.05, 1.18, 0.32, 0x00e5ff],
      [3.42, -1.02, -0.48, 0x8b5cf6],
    ];

    const pulseGeo = track(new T.SphereGeometry(0.068, 12, 12));
    const rings = ringSpecs.map(([r, rx, ry, color]) => {
      const ring = new T.Group();
      ring.rotation.set(rx, ry, 0);
      const pts = Array.from(
        { length: 96 },
        (_, i) => new T.Vector3(Math.cos((i / 96) * Math.PI * 2) * r, Math.sin((i / 96) * Math.PI * 2) * r, 0),
      );
      const path = track(new T.BufferGeometry().setFromPoints(pts));
      const pulseMat = track(new T.MeshBasicMaterial({ color: 0xb8f8ff }));
      const pulse = new T.Mesh(pulseGeo, pulseMat);
      ring.add(new T.LineLoop(path, lineMat(color, 0.28)), pulse);
      orb.add(ring);
      return { pulse, r };
    });

    let mx = 0;
    let my = 0;
    let raf = 0;
    const maxDist = isMobile ? 2.6 : 2.9;

    const draw = (ms: number) => {
      const t = ms / 1000;
      const wide = el.clientWidth > 900;
      const maxScroll = Math.max(document.documentElement.scrollHeight - innerHeight, 1);
      const scrollRatio = Math.min(scrollY / maxScroll, 1);
      const heroProgress = Math.min(scrollY / Math.max(innerHeight, 1), 1);

      if (!still) {
        let k = 0;
        for (let i = 0; i < N * 3; i++) {
          pos[i] += vel[i];
          const lim = bounds[i % 3];
          if (Math.abs(pos[i]) > lim) vel[i] *= -1;
        }
        for (let i = 0; i < N; i++) {
          for (let j = i + 1; j < N; j++) {
            const a = i * 3;
            const b = j * 3;
            const dist = Math.hypot(pos[a] - pos[b], pos[a + 1] - pos[b + 1], pos[a + 2] - pos[b + 2]);
            if (dist < maxDist) {
              links[k] = pos[a];
              links[k + 1] = pos[a + 1];
              links[k + 2] = pos[a + 2];
              links[k + 3] = pos[b];
              links[k + 4] = pos[b + 1];
              links[k + 5] = pos[b + 2];
              k += 6;
            }
          }
        }
        lg.setDrawRange(0, k / 3);
        pg.attributes.position.needsUpdate = true;
        lg.attributes.position.needsUpdate = true;
      }

      stars.rotation.y = t * 0.012;
      stars.rotation.x = scrollRatio * 0.25;

      shells.forEach((s, i) => {
        s.rotation.set(t * 0.045 * (i + 1), t * 0.11 * (i % 2 ? -1 : 1), t * 0.02 * (i + 1));
      });
      rings.forEach(({ pulse, r }, i) => {
        const angle = t * (0.72 + i * 0.35);
        pulse.position.set(Math.cos(angle) * r, Math.sin(angle) * r, 0);
      });

      const targetX = wide ? 4.1 * (1 - heroProgress * 0.85) : 0;
      const targetY = wide ? -0.15 + Math.sin(scrollRatio * Math.PI) * 0.45 : 2.1;
      const targetZ = -heroProgress * 4.2;
      orb.position.set(targetX, targetY, targetZ);
      orb.scale.setScalar(wide ? 1 - heroProgress * 0.16 : 0.62);

      cam.position.x += (mx * 1.4 - cam.position.x) * 0.035;
      cam.position.y += (-my * 1.0 - cam.position.y) * 0.035;
      cam.position.z = 10.2;
      cam.lookAt(0, 0, 0);

      gl.render(scene, cam);
    };

    const loop = (ms: number) => {
      draw(ms);
      raf = requestAnimationFrame(loop);
    };

    const resize = () => {
      gl.setPixelRatio(Math.min(devicePixelRatio, isMobile ? 1.25 : 1.5));
      gl.setSize(el.clientWidth, el.clientHeight);
      cam.aspect = el.clientWidth / el.clientHeight;
      cam.updateProjectionMatrix();
      draw(still ? 0 : performance.now());
    };

    const handleMove = (e: PointerEvent) => {
      if (!still) {
        mx = e.clientX / innerWidth - 0.5;
        my = e.clientY / innerHeight - 0.5;
      }
    };

    addEventListener('resize', resize);
    addEventListener('pointermove', handleMove, { passive: true });
    resize();

    if (!still) raf = requestAnimationFrame(loop);

    return () => {
      cancelAnimationFrame(raf);
      removeEventListener('resize', resize);
      removeEventListener('pointermove', handleMove);
      disposables.forEach((d) => d.dispose());
      gl.dispose();
      gl.domElement.remove();
    };
  }, []);

  return <div ref={host} className={`scene${fallback ? ' fallback' : ''}`} aria-hidden="true" />;
}
