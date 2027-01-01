/**
 * Homepage scroll story: tablet + generic VR-bril, then into Elektrotechniek VR.
 * Loads only on the homepage. Falls back to stills when WebGL or motion is unavailable.
 */
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const story = document.getElementById('productverhaal');
if (story) {
  initStory(story);
}

function initStory(root) {
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const live = root.querySelector('.product-story-live');
  const canvas = root.querySelector('#storyCanvas');
  const copies = Array.from(root.querySelectorAll('[data-story-copy]'));
  const elektroLayer = root.querySelector('.story-elektro');
  if (!live || !canvas) return;

  if (reduceMotion || !webglAvailable()) {
    root.classList.add('is-static');
    return;
  }

  const renderer = new THREE.WebGLRenderer({
    canvas,
    antialias: true,
    alpha: false,
    powerPreference: 'high-performance',
  });
  renderer.setClearColor(0xf2f6fa, 1);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.0;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0xf2f6fa);
  scene.fog = new THREE.Fog(0xf2f6fa, 2.4, 5.2);

  const camera = new THREE.PerspectiveCamera(32, 1, 0.02, 20);
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  if ('environmentIntensity' in scene) scene.environmentIntensity = 0.72;

  scene.add(new THREE.HemisphereLight(0xffffff, 0xd5dee8, 0.72));
  const key = new THREE.DirectionalLight(0xffffff, 1.35);
  key.position.set(0.9, 2.6, 1.6);
  key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048);
  key.shadow.camera.near = 0.2;
  key.shadow.camera.far = 8;
  key.shadow.camera.left = -1.6;
  key.shadow.camera.right = 1.6;
  key.shadow.camera.top = 1.6;
  key.shadow.camera.bottom = -1.6;
  key.shadow.bias = -0.0004;
  key.shadow.radius = 3;
  scene.add(key);
  const fill = new THREE.DirectionalLight(0xe7eef6, 0.38);
  fill.position.set(-1.8, 1.2, 1.1);
  scene.add(fill);
  const rim = new THREE.DirectionalLight(0xffffff, 0.28);
  rim.position.set(0.2, 1.4, -1.6);
  scene.add(rim);

  // Shadow-only floor: the page background stays continuous, with a soft contact shadow.
  const floor = new THREE.Mesh(
    new THREE.PlaneGeometry(8, 8),
    new THREE.ShadowMaterial({ opacity: 0.22 })
  );
  floor.rotation.x = -Math.PI / 2;
  floor.position.y = 0;
  floor.receiveShadow = true;
  scene.add(floor);

  const product = new THREE.Group();
  scene.add(product);

  let tablet = null;
  let headset = null;
  let ready = false;
  let progress = 0;
  let target = 0;
  let raf = 0;
  let running = false;

  const loader = new GLTFLoader();
  loader.load(
    'assets/models/product-set.glb',
    (gltf) => {
      const model = gltf.scene;
      model.traverse((obj) => {
        if (obj.isMesh) {
          obj.castShadow = true;
          obj.receiveShadow = true;
          if (obj.name === 'TabletScreen' && obj.material) {
            obj.material.emissiveIntensity = 0.55;
            obj.material.color.set(0xffffff);
            obj.material.toneMapped = true;
          }
        }
      });
      tablet = model.getObjectByName('TabletRoot');
      headset = model.getObjectByName('HeadsetRoot');
      if (tablet) {
        tablet.userData.baseQuat = tablet.quaternion.clone();
        tablet.userData.baseY = tablet.position.y;
      }
      if (headset) {
        headset.userData.baseQuat = headset.quaternion.clone();
        headset.userData.baseY = headset.position.y;
      }
      const screen = model.getObjectByName('TabletScreen');
      if (screen && screen.material) {
        const map = screen.material.map || screen.material.emissiveMap || null;
        if (map) {
          map.colorSpace = THREE.SRGBColorSpace;
          screen.material = new THREE.MeshBasicMaterial({ map, toneMapped: false });
        }
      }
      product.add(model);
      poseBase();
      ready = true;
      document.documentElement.classList.add('has-story-live');
      live.hidden = false;
      resize();
      start();
      apply(0);
    },
    undefined,
    () => {
      root.classList.add('is-static');
    }
  );

  const worldUp = new THREE.Vector3(0, 1, 0);

  function yawOnFloor(object, yaw) {
    // Yaw around world up. Local rotateY rolls a leaned tablet onto its corner.
    const turn = new THREE.Quaternion().setFromAxisAngle(worldUp, yaw);
    object.quaternion.copy(turn).multiply(object.userData.baseQuat || object.quaternion);
  }

  function poseBase() {
    const narrow = window.innerWidth < 760;
    if (tablet) {
      const tabletScale = narrow ? 1.12 : 1.54;
      yawOnFloor(tablet, narrow ? 0.32 : 0.44);
      tablet.scale.setScalar(tabletScale);
      tablet.position.set(narrow ? -0.13 : -0.28, (tablet.userData.baseY || 0) * tabletScale, 0.0);
    }
    if (headset) {
      const headsetScale = narrow ? 1.16 : 1.64;
      yawOnFloor(headset, narrow ? -0.36 : -0.50);
      headset.scale.setScalar(headsetScale);
      headset.position.set(narrow ? 0.14 : 0.30, (headset.userData.baseY || 0) * headsetScale, 0.02);
    }
  }

  function resize() {
    const parent = canvas.parentElement;
    const w = Math.max(1, Math.round(parent.clientWidth || window.innerWidth));
    const h = Math.max(1, Math.round(parent.clientHeight || (window.innerHeight - 70)));
    const dpr = Math.min(window.devicePixelRatio || 1, window.innerWidth < 760 ? 1.5 : 1.75);
    renderer.setPixelRatio(dpr);
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    poseBase();
  }

  function readProgress() {
    const total = root.offsetHeight - window.innerHeight;
    if (total <= 0) return 0;
    const top = root.getBoundingClientRect().top;
    return Math.min(1, Math.max(0, -top / total));
  }

  function lerp(a, b, t) {
    return a + (b - a) * t;
  }

  function smoothstep(t) {
    const x = Math.min(1, Math.max(0, t));
    return x * x * (3 - 2 * x);
  }

  function range(p, a, b) {
    return smoothstep((p - a) / (b - a));
  }

  function apply(p) {
    if (!ready) return;
    const narrow = window.innerWidth < 760;
    const zoom = range(p, 0.06, 0.36);
    const turn = range(p, 0.34, 0.60);
    const enter = range(p, 0.60, 0.82);
    const inside = range(p, 0.76, 0.92);

    if (tablet) {
      tablet.visible = zoom < 0.96;
      const fade = 1 - range(p, 0.26, 0.46);
      tablet.traverse((obj) => {
        if (obj.isMesh && obj.material) {
          obj.material.transparent = fade < 0.99;
          obj.material.opacity = fade;
          obj.material.depthWrite = fade > 0.95;
        }
      });
    }

    if (headset) {
      const startYaw = narrow ? -0.36 : -0.50;
      yawOnFloor(headset, lerp(startYaw, Math.PI, turn));
      const headsetScale = headset.scale.x || 1;
      const baseY = (headset.userData.baseY || 0) * headsetScale;
      headset.position.y = lerp(baseY, baseY + (narrow ? 0.02 : 0.015), Math.max(turn, zoom * 0.7));
    }

    const headY = headset ? headset.position.y : 0;
    const headX = headset ? headset.position.x : 0.2;
    // Hero: both products fully in frame, sitting on the floor below the headline.
    // Look above the products so they sit in the lower half, fully under the headline.
    const camZ = lerp(narrow ? 1.82 : 1.66, narrow ? 1.06 : 0.90, zoom) - enter * (narrow ? 0.48 : 0.58);
    const camY = lerp(narrow ? 0.32 : 0.30, headY + 0.04, zoom);
    const camX = lerp(0.0, headX, zoom);
    camera.position.set(camX, camY, camZ);
    const lookX = lerp(0.0, headX, zoom);
    const lookY = lerp(narrow ? 0.24 : 0.24, headY + 0.01, zoom);
    camera.lookAt(lookX, lookY, 0.02);

    if (headset) {
      const hide = 1 - range(p, 0.74, 0.88);
      const strapHide = 1 - range(p, 0.36, 0.50);
      headset.traverse((obj) => {
        if (obj.isMesh && obj.material) {
          const strapPart = obj.name === 'HeadsetStrap' || obj.name === 'HeadsetPad' || obj.name === 'HeadsetTopStrap';
          const opacity = strapPart ? Math.min(hide, strapHide) : hide;
          obj.material.transparent = opacity < 0.99;
          obj.material.opacity = opacity;
        }
      });
    }

    const floorFade = Math.max(inside, range(p, 0.22, 0.48));
    floor.material.opacity = 0.22 * (1 - floorFade);
    floor.visible = floorFade < 0.98;
    scene.background.set(inside > 0.5 ? 0x1a1d22 : 0xf2f6fa);
    renderer.setClearColor(inside > 0.5 ? 0x1a1d22 : 0xf2f6fa, 1);

    if (elektroLayer) {
      elektroLayer.style.opacity = String(inside);
      elektroLayer.style.transform = 'scale(' + (1.08 - inside * 0.08) + ')';
    }
    const insideCopy = root.querySelector('.story-copy-inside');
    if (insideCopy) insideCopy.classList.toggle('is-on-dark', inside > 0.42);

    copies.forEach((el) => {
      const from = Number(el.dataset.from);
      const to = Number(el.dataset.to);
      const midIn = from <= 0 ? 1 : range(p, from, from + 0.06);
      const midOut = to >= 1 ? 1 : 1 - range(p, to - 0.06, to);
      const vis = Math.min(midIn, midOut);
      el.style.opacity = String(vis);
      el.style.transform = 'translateX(-50%) translateY(' + ((1 - vis) * 12) + 'px)';
      el.setAttribute('aria-hidden', vis < 0.2 ? 'true' : 'false');
    });

    renderer.render(scene, camera);
  }

  function tick() {
    if (!running) return;
    target = readProgress();
    progress += (target - progress) * 0.32;
    if (Math.abs(target - progress) < 0.0004) progress = target;
    apply(progress);
    raf = requestAnimationFrame(tick);
  }

  function start() {
    if (running) return;
    running = true;
    raf = requestAnimationFrame(tick);
  }

  function stop() {
    running = false;
    if (raf) cancelAnimationFrame(raf);
  }

  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) start();
        else stop();
      });
    },
    { threshold: 0.01 }
  );
  io.observe(root);

  window.addEventListener('resize', () => {
    resize();
    apply(progress);
  });

  document.addEventListener('visibilitychange', () => {
    if (document.hidden) stop();
    else if (root.getBoundingClientRect().bottom > 0) start();
  });
}

function webglAvailable() {
  try {
    const c = document.createElement('canvas');
    return !!(c.getContext('webgl2') || c.getContext('webgl'));
  } catch (_) {
    return false;
  }
}
