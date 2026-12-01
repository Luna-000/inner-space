(() => {
  const KEY = "inner-space-script-v2";

  const POSE_SRC = {
    standing: "art/chibi/stand.png?v=5",
    walking: "art/chibi/walk/walk-0.png?v=5",
    looking: "art/chibi/look.png?v=5",
    sitting: "art/chibi/sit.png?v=5",
    sleeping: "art/chibi/sleep.png?v=5",
    spinning: "art/chibi/spin.png?v=5",
    singing: "art/chibi/sing.png?v=5",
    noticed: "art/chibi/notice.png?v=5",
    surprise: "art/chibi/surprise.png?v=5",
    question: "art/chibi/question.png?v=5",
    shy: "art/chibi/shy.png?v=5",
    happy: "art/chibi/happy.png?v=5",
    pet: "art/chibi/pet.png?v=5"
  };

  const TOUCH_POSES = ["surprise", "question", "shy", "happy", "pet"];
  const TOUCH_FRAMES = {
    surprise: { src: ["art/chibi/touch/surprise-0.png", "art/chibi/touch/surprise-1.png", "art/chibi/touch/surprise-2.png", "art/chibi/touch/surprise-3.png", "art/chibi/touch/surprise-4.png"], ms: [60, 70, 100, 70] },
    question: { src: ["art/chibi/touch/question-0.png", "art/chibi/touch/question-1.png", "art/chibi/touch/question-2.png", "art/chibi/touch/question-3.png", "art/chibi/touch/question-4.png"], ms: [80, 80, 90, 80] },
    shy: { src: ["art/chibi/touch/shy-0.png", "art/chibi/touch/shy-1.png", "art/chibi/touch/shy-2.png", "art/chibi/touch/shy-3.png"], ms: [70, 80, 90] },
    happy: { src: ["art/chibi/touch/happy-0.png", "art/chibi/touch/happy-1.png", "art/chibi/touch/happy-2.png", "art/chibi/touch/happy-3.png", "art/chibi/touch/happy-4.png"], ms: [60, 80, 60, 80] },
    pet: { src: ["art/chibi/touch/pet-0.png", "art/chibi/touch/pet-1.png", "art/chibi/touch/pet-2.png", "art/chibi/touch/pet-3.png"], ms: [90, 110, 120] }
  };
  const WALK_FRAMES = ["art/chibi/walk/walk-0.png", "art/chibi/walk/walk-1.png", "art/chibi/walk/walk-2.png", "art/chibi/walk/walk-3.png", "art/chibi/walk/walk-4.png", "art/chibi/walk/walk-5.png"];

  const ROOMS = {
    gallery: {
      src: "art/room-gallery.jpg",
      horizon: 41,
      lane: { y: 95, x0: 14, x1: 80 },
      solid: [
        { x: 50, y: 62, w: 24, h: 28 },
        { x: 82, y: 16, w: 16, h: 66 }
      ],
      spots: {
        photos: { x: 1, y: 2, w: 46, h: 56 },
        window: { x: 46, y: 18, w: 35, h: 46 },
        blossom: { x: 55, y: 36, w: 24, h: 26 },
        chair: { x: 51, y: 48, w: 24, h: 32 },
        crystals: { x: 81, y: 16, w: 18, h: 62 },
        moon: { x: 66, y: 18, w: 10, h: 12 }
      },
      route: [
        { x: 58, y: 95, pose: "looking", look: "window" },
        { x: 40, y: 95, pose: "standing" },
        { x: 24, y: 95, pose: "looking", look: "photos" },
        { x: 63, y: 86, pose: "sitting", look: "chair" },
        { x: 78, y: 95, pose: "looking", look: "crystals" },
        { x: 68, y: 95, pose: "looking", look: "blossom" },
        { x: 30, y: 96, pose: "sleeping" },
        { x: 46, y: 95, pose: "spinning" },
        { x: 72, y: 95, pose: "singing" },
        { x: 64, y: 95, pose: "looking", look: "moon" }
      ],
      approach: {
        photos: { x: 24, y: 95, pose: "looking", look: "photos" },
        window: { x: 58, y: 95, pose: "looking", look: "window" },
        blossom: { x: 68, y: 95, pose: "looking", look: "blossom" },
        chair: { x: 63, y: 86, pose: "sitting", look: "chair" },
        crystals: { x: 78, y: 95, pose: "looking", look: "crystals" },
        moon: { x: 64, y: 95, pose: "looking", look: "moon" }
      }
    },
    white: {
      src: "art/room-white.jpg?v=31",
      horizon: 48,
      loftHeight: 12,
      loft: { x0: 62, x1: 78, y: 31 },
      stair: [
        { x: 44, y: 72, climb: 0 },
        { x: 47, y: 64, climb: 0.22 },
        { x: 50, y: 56, climb: 0.45 },
        { x: 52, y: 48, climb: 0.68 },
        { x: 55, y: 36, climb: 0.86 },
        { x: 60, y: 31, climb: 1 }
      ],
      stairGate: [
        { x: 40, y: 94 }
      ],
      lane: { y: 94, x0: 12, x1: 86 },
      solid: [
        { x: 54, y: 58, w: 28, h: 21 },
        { x: 86, y: 52, w: 14, h: 38 },
        { x: 76, y: 78, w: 12, h: 10 }
      ],
      spots: {
        window: { x: 2, y: 0, w: 38, h: 64 },
        blossom: { x: 6, y: 10, w: 32, h: 46 },
        hearth: { x: 0, y: 64, w: 16, h: 24 },
        stairs: { x: 40, y: 46, w: 16, h: 30 },
        eye: { x: 58, y: 2, w: 26, h: 22 },
        bottles: { x: 56, y: 38, w: 28, h: 20 },
        piano: { x: 80, y: 52, w: 20, h: 42 },
        moon: { x: 14, y: 6, w: 10, h: 12 },
        lamp: [
          { x: 1, y: 32, w: 8, h: 16 },
          { x: 90, y: 30, w: 8, h: 16 }
        ],
        counter: { x: 56, y: 60, w: 22, h: 18 }
      },
      route: [
        { x: 22, y: 94, pose: "looking", look: "window" },
        { x: 36, y: 94, pose: "standing" },
        { x: 28, y: 94, pose: "looking", look: "blossom" },
        { x: 14, y: 94, pose: "looking", look: "hearth" },
        { x: 62, y: 94, pose: "looking", look: "bottles" },
        { x: 86, y: 82, pose: "sitting", look: "piano" },
        { x: 32, y: 95, pose: "sleeping" },
        { x: 46, y: 94, pose: "spinning" },
        { x: 54, y: 94, pose: "singing" },
        { x: 68, y: 31, pose: "looking", look: "eye", level: "loft" },
        { x: 74, y: 31, pose: "looking", look: "stairs", level: "loft" },
        { x: 66, y: 31, pose: "standing", level: "loft" },
        { x: 20, y: 94, pose: "looking", look: "moon" },
        { x: 20, y: 94, pose: "looking", look: "lamp" },
        { x: 66, y: 94, pose: "looking", look: "counter" }
      ],
      approach: {
        window: { x: 22, y: 94, pose: "looking", look: "window" },
        blossom: { x: 28, y: 94, pose: "looking", look: "blossom" },
        hearth: { x: 14, y: 94, pose: "looking", look: "hearth" },
        stairs: { x: 70, y: 31, pose: "looking", look: "stairs", level: "loft" },
        eye: { x: 68, y: 31, pose: "looking", look: "eye", level: "loft" },
        bottles: { x: 62, y: 94, pose: "looking", look: "bottles" },
        piano: { x: 86, y: 82, pose: "sitting", look: "piano" },
        moon: { x: 20, y: 94, pose: "looking", look: "moon" },
        lamp: { x: 20, y: 94, pose: "looking", look: "lamp" },
        counter: { x: 66, y: 94, pose: "looking", look: "counter" }
      }
    },
    living: {
      src: "art/room-living.jpg?v=2",
      horizon: 46,
      loftHeight: 17,
      loft: { x0: 32, x1: 48, y: 41 },
      stair: [
        { x: 62, y: 73, climb: 0 },
        { x: 59, y: 62, climb: 0.34 },
        { x: 55, y: 50, climb: 0.67 },
        { x: 46, y: 41, climb: 1 }
      ],
      stairGate: [
        { x: 70, y: 98 },
        { x: 70, y: 74, climbPace: true }
      ],
      lane: { y: 98, x0: 18, x1: 94 },
      solid: [
        { x: 28, y: 76, w: 26, h: 20 },
        { x: 48, y: 76, w: 20, h: 20 },
        { x: 72, y: 74, w: 20, h: 22 }
      ],
      spots: {
        sky: { x: 18, y: 0, w: 52, h: 15 },
        bed: { x: 34, y: 27, w: 24, h: 9 },
        stairs: [
          { x: 0, y: 18, w: 16, h: 62 },
          { x: 54, y: 18, w: 20, h: 54 }
        ],
        doors: [
          { x: 4, y: 8, w: 12, h: 22 },
          { x: 16, y: 36, w: 34, h: 24 }
        ],
        clock: { x: 29, y: 38, w: 7, h: 18 },
        books: { x: 46, y: 34, w: 14, h: 34 },
        window: { x: 70, y: 8, w: 26, h: 54 },
        blossom: { x: 70, y: 22, w: 12, h: 32 },
        hearth: { x: 90, y: 56, w: 10, h: 20 },
        sofa: [
          { x: 30, y: 78, w: 24, h: 12 },
          { x: 72, y: 76, w: 18, h: 14 }
        ],
        flowers: { x: 56, y: 74, w: 12, h: 12 },
        moon: { x: 76, y: 10, w: 8, h: 10 },
        lamp: { x: 88, y: 34, w: 8, h: 14 },
        pendant: { x: 47, y: 12, w: 12, h: 18 }
      },
      route: [
        { x: 46, y: 98, pose: "looking", look: "sky" },
        { x: 36, y: 98, pose: "looking", look: "bed" },
        { x: 22, y: 98, pose: "looking", look: "doors" },
        { x: 26, y: 98, pose: "looking", look: "clock" },
        { x: 46, y: 98, pose: "looking", look: "books" },
        { x: 70, y: 98, pose: "looking", look: "stairs" },
        { x: 84, y: 98, pose: "looking", look: "window" },
        { x: 80, y: 98, pose: "looking", look: "blossom" },
        { x: 94, y: 98, pose: "looking", look: "hearth" },
        { x: 45, y: 90, pose: "sitting", look: "sofa" },
        { x: 79, y: 89, pose: "sitting", look: "sofa" },
        { x: 58, y: 98, pose: "looking", look: "flowers" },
        { x: 22, y: 98, pose: "sleeping" },
        { x: 50, y: 98, pose: "spinning" },
        { x: 74, y: 98, pose: "singing" },
        { x: 42, y: 98, pose: "standing" },
        { x: 80, y: 98, pose: "looking", look: "moon" },
        { x: 90, y: 98, pose: "looking", look: "lamp" },
        { x: 52, y: 98, pose: "looking", look: "pendant" },
        { x: 40, y: 41, pose: "looking", look: "bed", level: "loft" },
        { x: 34, y: 41, pose: "looking", look: "sky", level: "loft" },
        { x: 33, y: 40, pose: "sleeping", level: "loft" },
        { x: 44, y: 41, pose: "standing", level: "loft" }
      ],
      approach: {
        sky: { x: 36, y: 41, pose: "looking", look: "sky", level: "loft" },
        bed: { x: 38, y: 41, pose: "looking", look: "bed", level: "loft" },
        doors: { x: 22, y: 98, pose: "looking", look: "doors" },
        clock: { x: 26, y: 98, pose: "looking", look: "clock" },
        books: { x: 46, y: 98, pose: "looking", look: "books" },
        stairs: { x: 42, y: 41, pose: "looking", look: "stairs", level: "loft" },
        window: { x: 84, y: 98, pose: "looking", look: "window" },
        blossom: { x: 80, y: 98, pose: "looking", look: "blossom" },
        hearth: { x: 94, y: 98, pose: "looking", look: "hearth" },
        sofa: { x: 45, y: 90, pose: "sitting", look: "sofa" },
        flowers: { x: 58, y: 98, pose: "looking", look: "flowers" },
        moon: { x: 80, y: 98, pose: "looking", look: "moon" },
        lamp: { x: 90, y: 98, pose: "looking", look: "lamp" },
        pendant: { x: 52, y: 98, pose: "looking", look: "pendant" }
      }
    }
  };

  const DWELL = {
    looking: [5200, 8400],
    sitting: [7000, 11000],
    standing: [1600, 2800],
    walking: [800, 1400],
    noticed: [1200, 1800],
    sleeping: [8000, 13000],
    spinning: [2400, 4200],
    singing: [4200, 7000]
  };

  const actor = document.getElementById("actor");
  const sprite = document.getElementById("sprite");
  const roomImg = document.getElementById("room");
  const spotsLayer = document.getElementById("spots");
  const viewport = document.getElementById("viewport");
  const scene = document.getElementById("scene");
  const dialogue = document.getElementById("dialogue");
  const whoEl = dialogue.querySelector(".who");
  const speakerEl = dialogue.querySelector(".speaker");
  const aboutEl = dialogue.querySelector(".about");
  const lineEl = dialogue.querySelector(".line");
  const tapHint = dialogue.querySelector(".tap-hint");
  const editor = document.getElementById("editor");
  const fields = document.getElementById("editor-fields");
  const statusEl = document.getElementById("editor-status");

  const centers = {};
  const cursors = Object.create(null);

  let script = loadScript();
  let pos = { x: 58, y: 92 };
  let room = ROOMS.gallery;
  let face = 1;
  let state = { pose: "standing", look: null };
  let moveToken = 0;
  let held = false;
  let holdGen = 0;
  let pending = null;
  let lastDest = null;
  let dialogueMode = null;
  let dialogueTopic = null;
  let silenced = false;
  let advanceWait = null;
  let lineGen = 0;
  let attention = { pose: "standing", look: null };
  let touchPlay = 0;
  let walkPlay = 0;
  let walkingClip = false;

  function buildHotspots() {
    spotsLayer.replaceChildren();
    Object.keys(centers).forEach((id) => delete centers[id]);
    Object.entries(room.spots).forEach(([id, spot]) => {
      const boxes = Array.isArray(spot) ? spot : [spot];
      boxes.forEach((box) => {
        const button = document.createElement("button");
        button.type = "button";
        button.className = "hotspot";
        button.dataset.id = id;
        button.style.left = `${box.x}%`;
        button.style.top = `${box.y}%`;
        button.style.width = `${box.w}%`;
        button.style.height = `${box.h}%`;
        const item = script.items[id];
        if (item) button.setAttribute("aria-label", item.name);
        button.addEventListener("click", (event) => {
          event.stopPropagation();
          openItem(id);
        });
        button.addEventListener("keydown", (event) => {
          if (event.key === "Enter" || event.key === " ") {
            event.preventDefault();
            openItem(id);
          }
        });
        spotsLayer.append(button);
      });
      const box = boxes[0];
      centers[id] = { x: box.x + box.w / 2, y: box.y + box.h / 2 };
    });
  }

  actor.addEventListener("click", (event) => {
    event.stopPropagation();
    openCharacter();
  });
  actor.addEventListener("keydown", (event) => {
    if (event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      openCharacter();
    }
  });
  roomImg.addEventListener("click", () => closeDialogue());
  roomImg.addEventListener("load", () => requestAnimationFrame(revealActor));
  document.getElementById("room-btn").addEventListener("click", () => {
    const order = [ROOMS.gallery, ROOMS.white, ROOMS.living];
    showRoom(order[(order.indexOf(room) + 1) % order.length]);
  });
  dialogue.addEventListener("click", (event) => {
    event.stopPropagation();
    closeDialogue();
  });
  document.getElementById("frame").addEventListener("contextmenu", (event) => event.preventDefault());
  const artGallery = document.getElementById("art-gallery");
  const artGrid = document.getElementById("art-grid");
  [
    ["立ち", "art/kuro-stand.png"],
    ["見ている", "art/kuro-look.png"],
    ["座り", "art/kuro-sit.png"],
    ["眠り", "art/kuro-sleep.png"],
    ["くるくる", "art/kuro-spin.png"],
    ["歌", "art/kuro-sing.png"],
    ["気づき", "art/kuro-notice.png"],
    ["びっくり", "art/kuro-surprise.png"],
    ["はてな", "art/kuro-question.png"],
    ["てれ", "art/kuro-shy.png"],
    ["うれしい", "art/kuro-happy.png"],
    ["なで", "art/kuro-pet.png"]
  ].forEach(([label, src]) => {
    const figure = document.createElement("figure");
    const img = document.createElement("img");
    img.src = src;
    img.alt = label;
    const caption = document.createElement("figcaption");
    caption.textContent = label;
    figure.append(img, caption);
    artGrid.append(figure);
  });
  document.getElementById("art-btn").addEventListener("click", () => {
    artGallery.hidden = false;
  });
  document.getElementById("art-close").addEventListener("click", () => {
    artGallery.hidden = true;
  });

  document.getElementById("edit-btn").addEventListener("click", openEditor);
  document.getElementById("editor-save").addEventListener("click", saveEditor);
  document.getElementById("editor-close").addEventListener("click", closeEditor);
  document.getElementById("editor-export").addEventListener("click", exportScript);
  document.getElementById("editor-reset").addEventListener("click", resetScript);
  document.getElementById("editor-import").addEventListener("change", importScript);
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    if (!editor.hidden) closeEditor();
    else closeDialogue();
  });

  showRoom(ROOMS.gallery);
  life();

  function clone(value) {
    return JSON.parse(JSON.stringify(value));
  }

  function cleanLines(list) {
    if (!Array.isArray(list)) return [];
    return list.map((line) => String(line).trim()).filter(Boolean);
  }

  function loadScript() {
    const base = clone(window.STORY);
    let saved = null;
    try {
      saved = JSON.parse(localStorage.getItem(KEY) || "null");
    } catch (error) {
      saved = null;
    }
    if (!saved || typeof saved !== "object") return base;
    applySaved(base, saved);
    return base;
  }

  function applySaved(base, saved) {
    if (typeof saved.selfName === "string" && saved.selfName.trim()) base.selfName = saved.selfName.trim();
    if (typeof saved.characterName === "string" && saved.characterName.trim()) {
      base.characterName = saved.characterName.trim();
    }
    if (typeof saved.autoSpeech === "boolean") base.autoSpeech = saved.autoSpeech;
    if (saved.items) {
      Object.keys(base.items).forEach((id) => {
        if (Array.isArray(saved.items[id])) base.items[id].lines = cleanLines(saved.items[id]);
      });
    }
    if (saved.watching) {
      Object.keys(base.watching).forEach((id) => {
        if (Array.isArray(saved.watching[id])) base.watching[id] = cleanLines(saved.watching[id]);
      });
    }
    if (saved.touched) {
      Object.keys(base.touched).forEach((id) => {
        if (Array.isArray(saved.touched[id])) base.touched[id] = cleanLines(saved.touched[id]);
      });
    }
  }

  function serialize(source) {
    const items = {};
    const watching = {};
    const touched = {};
    Object.keys(source.items).forEach((id) => {
      items[id] = source.items[id].lines.slice();
    });
    Object.keys(source.watching).forEach((id) => {
      watching[id] = source.watching[id].slice();
    });
    Object.keys(source.touched).forEach((id) => {
      touched[id] = source.touched[id].slice();
    });
    return {
      selfName: source.selfName,
      characterName: source.characterName,
      autoSpeech: source.autoSpeech !== false,
      items,
      watching,
      touched
    };
  }

  function applyScriptLabels() {
    document.title = script.title || "内側の部屋";
    actor.setAttribute("aria-label", script.characterName);
    document.querySelectorAll(".hotspot").forEach((el) => {
      const item = script.items[el.dataset.id];
      if (item) el.setAttribute("aria-label", item.name);
    });
  }

  function cycle(key, lines) {
    const list = cleanLines(lines);
    if (!list.length) return "……";
    const index = cursors[key] || 0;
    cursors[key] = (index + 1) % list.length;
    return list[index];
  }

  function setFace(next) {
    face = next >= 0 ? 1 : -1;
    actor.classList.toggle("face-left", face < 0);
  }

  function faceToward(x, look) {
    const center = look && centers[look];
    if (!center) return;
    setFace(center.x >= x ? 1 : -1);
  }

  function groundHeight(y) {
    const depth = Math.max(12, y - (room.horizon || 42));
    return Math.min(90, (depth / 100 / 0.977) * 100);
  }

  function renderActor() {
    actor.style.left = `${pos.x}%`;
    actor.style.top = `${pos.y}%`;
    const climb = pos.climb || 0;
    const ground = groundHeight(pos.y);
    const loft = room.loftHeight || ground;
    const foot = room.stair ? groundHeight(room.stair[0].y) : ground;
    const raw = climb > 0 ? foot * (1 - climb) + loft * climb : ground;
    const css = Math.max(12, raw * 0.66);
    actor.style.height = `${css}%`;
  }

  function playTouchFrames(pose) {
    const token = ++touchPlay;
    const clip = TOUCH_FRAMES[pose];
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    let index = reduce ? clip.src.length - 1 : 0;
    const show = () => {
      if (token !== touchPlay || state.pose !== pose) return;
      sprite.src = `${clip.src[index]}?v=5`;
      if (reduce || index >= clip.src.length - 1) return;
      const wait = clip.ms[index] || 140;
      index += 1;
      setTimeout(show, wait);
    };
    show();
  }

  function playWalkFrames() {
    if (walkingClip) return;
    walkingClip = true;
    const token = ++walkPlay;
    let index = 0;
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const show = () => {
      if (token !== walkPlay || state.pose !== "walking") {
        if (token === walkPlay) walkingClip = false;
        return;
      }
      sprite.src = `${WALK_FRAMES[index]}?v=5`;
      if (reduce) return;
      index = (index + 1) % WALK_FRAMES.length;
      setTimeout(show, 160);
    };
    show();
  }

  function applyPose() {
    ["standing", "walking", "looking", "sitting", "sleeping", "spinning", "singing", "noticed", "surprise", "question", "shy", "happy", "pet"].forEach((name) => {
      actor.classList.toggle(name, name === state.pose);
    });
    if (state.pose === "walking") {
      touchPlay += 1;
      sprite.style.animation = "none";
      playWalkFrames();
      return;
    }
    walkingClip = false;
    walkPlay += 1;
    if (TOUCH_POSES.includes(state.pose)) {
      sprite.style.animation = "none";
      playTouchFrames(state.pose);
      return;
    }
    touchPlay += 1;
    sprite.style.animation = "";
    const src = POSE_SRC[state.pose] || POSE_SRC.standing;
    if (!sprite.getAttribute("src") || !sprite.src.endsWith(src)) sprite.src = src;
  }

  function revealActor() {
    const ax = (pos.x / 100) * scene.clientWidth;
    const margin = 56;
    if (ax < viewport.scrollLeft + margin || ax > viewport.scrollLeft + viewport.clientWidth - margin) {
      viewport.scrollLeft = Math.max(0, ax - viewport.clientWidth * 0.45);
    }
  }

  function showRoom(next) {
    room = next;
    cutMovement();
    held = false;
    holdGen += 1;
    pending = null;
    hideDialogue();
    const home = next.route.find((spot) => spot.pose === "standing") || next.route[0];
    pos.x = home.x;
    pos.y = home.y;
    pos.climb = 0;
    state.pose = "standing";
    state.look = null;
    roomImg.src = next.src;
    buildHotspots();
    applyScriptLabels();
    renderActor();
    applyPose();
    setFace(1);
  }

  function cutMovement() {
    moveToken += 1;
  }

  function waitWhile(predicate) {
    if (!predicate()) return Promise.resolve();
    return new Promise((resolve) => {
      const timer = setInterval(() => {
        if (!predicate()) {
          clearInterval(timer);
          resolve();
        }
      }, 80);
    });
  }

  function sleep(ms, token) {
    return new Promise((resolve) => {
      const started = performance.now();
      const timer = setInterval(() => {
        if (token !== moveToken) {
          clearInterval(timer);
          resolve(false);
          return;
        }
        if (performance.now() - started >= ms) {
          clearInterval(timer);
          resolve(true);
        }
      }, 50);
    });
  }

  function endClimb(dest) {
    if (dest.climb != null) return dest.climb;
    return dest.level === "loft" ? 1 : 0;
  }

  function hitsSolid(x, y) {
    const solids = room.solid || [];
    for (let i = 0; i < solids.length; i++) {
      const r = solids[i];
      if (x >= r.x && x <= r.x + r.w && y >= r.y && y <= r.y + r.h) return true;
    }
    return false;
  }

  function segmentHits(a, b) {
    const n = 18;
    for (let i = 1; i < n; i++) {
      const t = i / n;
      if (hitsSolid(a.x + (b.x - a.x) * t, a.y + (b.y - a.y) * t)) return true;
    }
    return false;
  }

  function structured(p) {
    return !p || p.level === "loft" || p.climbPace || (p.climb || 0) > 0.04;
  }

  function around(from, to) {
    if (structured(from) || structured(to) || !room.lane || !segmentHits(from, to)) return [to];
    const lane = room.lane;
    const a = { x: clamp(from.x, lane.x0, lane.x1), y: lane.y };
    const b = { x: clamp(to.x, lane.x0, lane.x1), y: lane.y };
    const out = [];
    if (Math.hypot(from.x - a.x, from.y - a.y) > 2) out.push(a);
    const prev = out.length ? out[out.length - 1] : from;
    if (Math.hypot(prev.x - b.x, prev.y - b.y) > 2) out.push(b);
    if (to.pose === "sitting" || !hitsSolid(to.x, to.y)) out.push(to);
    else if (!out.length) out.push(b);
    return out.length ? out : [to];
  }

  function expandGround(steps) {
    const out = [];
    let cursor = {
      x: pos.x,
      y: pos.y,
      climb: pos.climb || 0,
      level: (pos.climb || 0) > 0.5 ? "loft" : undefined
    };
    for (let i = 0; i < steps.length; i++) {
      const step = steps[i];
      const legs = around(cursor, step);
      for (let j = 0; j < legs.length; j++) out.push(legs[j]);
      cursor = step;
    }
    return out;
  }

  function pathTo(dest) {
    const stair = room.stair;
    const onLoft = (pos.climb || 0) > 0.5;
    const toLoft = dest.level === "loft";
    if (!stair || onLoft === toLoft) return expandGround([dest]);
    const climb = (toLoft ? stair : stair.slice().reverse()).map((step) => ({
      x: step.x,
      y: step.y,
      climb: step.climb,
      climbPace: true
    }));
    const gate = (room.stairGate || []).map((step) => ({
      x: step.x,
      y: step.y,
      climbPace: !!step.climbPace
    }));
    const mid = toLoft ? gate.concat(climb) : climb.concat(gate.slice().reverse());
    const last = toLoft ? { ...dest, climbPace: true } : dest;
    return expandGround(mid.concat(last));
  }

  function walkTo(dest, token) {
    return new Promise((resolve) => {
      const startX = pos.x;
      const startY = pos.y;
      const startClimb = pos.climb || 0;
      const destClimb = endClimb(dest);
      const dx = dest.x - startX;
      const dy = dest.y - startY;
      const distance = Math.hypot(dx, dy);
      if (distance < 3 && Math.abs(destClimb - startClimb) < 0.05) {
        pos.x = dest.x;
        pos.y = dest.y;
        pos.climb = destClimb;
        renderActor();
        resolve(token === moveToken);
        return;
      }
      setFace(dx >= 0 ? 1 : -1);
      state.pose = "walking";
      state.look = null;
      applyPose();
      const duration = dest.climbPace ? Math.max(280, distance * 55) : Math.max(1100, distance * 200);
      const started = performance.now();
      const frame = (now) => {
        if (token !== moveToken) {
          resolve(false);
          return;
        }
        const t = Math.min(1, (now - started) / duration);
        const eased = t * t * (3 - 2 * t);
        pos.x = startX + dx * eased;
        pos.y = startY + dy * eased;
        pos.climb = startClimb + (destClimb - startClimb) * eased;
        renderActor();
        if (t < 1) requestAnimationFrame(frame);
        else {
          revealActor();
          resolve(true);
        }
      };
      requestAnimationFrame(frame);
    });
  }

  const SPEAKS = new Set(["looking", "sitting", "sleeping", "spinning", "singing"]);

  function clamp(n, min, max) {
    return Math.max(min, Math.min(max, n));
  }

  function hereIsLoft() {
    return (pos.climb || 0) > 0.5;
  }

  function loftBox() {
    return room.loft || { x0: 32, x1: 48, y: 41 };
  }

  function clampX(n, spot) {
    if (spot && spot.level === "loft") {
      const loft = loftBox();
      return clamp(n, loft.x0, loft.x1);
    }
    if (room.lane) return clamp(n, room.lane.x0, room.lane.x1);
    return clamp(n, 18, 86);
  }

  function floorPoint() {
    if (hereIsLoft() && room.stair) {
      const loft = loftBox();
      return {
        x: loft.x0 + Math.random() * (loft.x1 - loft.x0),
        y: loft.y,
        level: "loft",
        climb: 1
      };
    }
    const lane = room.lane;
    if (lane) {
      for (let i = 0; i < 8; i++) {
        const x = lane.x0 + Math.random() * (lane.x1 - lane.x0);
        const y = lane.y + (Math.random() * 1.2 - 0.6);
        if (!hitsSolid(x, y)) return { x, y };
      }
      return { x: (lane.x0 + lane.x1) / 2, y: lane.y };
    }
    const home = room.route.find((spot) => spot.pose === "standing" && spot.level !== "loft") || { x: 48, y: 92 };
    return {
      x: clamp(home.x + (Math.random() * 42 - 21), 18, 86),
      y: clamp(home.y + (Math.random() * 4 - 2), home.y - 3, 95)
    };
  }

  function beatOf(pose) {
    const list = room.route.filter((spot) => !pose || spot.pose === pose);
    const pool = list.length ? list : room.route;
    const dest = pool[Math.floor(Math.random() * pool.length)];
    if (dest === lastDest && pool.length > 1) return beatOf(pose);
    return { ...dest, speak: true };
  }

  function stroll() {
    const points = [floorPoint(), floorPoint(), floorPoint()];
    return points.map((spot, index) => ({
      ...spot,
      pose: index === points.length - 1 ? "looking" : "standing",
      speak: index === points.length - 1
    }));
  }

  function pace() {
    const start = floorPoint();
    const away = { ...start, x: clampX(start.x + (Math.random() < 0.5 ? -16 : 16), start) };
    return [
      { ...away, pose: "standing", speak: false },
      { ...start, pose: "looking", speak: true }
    ];
  }

  function turnAbout() {
    const spot = hereIsLoft()
      ? { x: pos.x, y: pos.y, level: "loft", climb: 1 }
      : { x: pos.x, y: pos.y };
    return [
      { ...spot, pose: "looking", face: face > 0 ? -1 : 1, speak: false },
      { ...spot, pose: "looking", face: face > 0 ? 1 : -1, speak: true }
    ];
  }

  function hesitate() {
    const start = floorPoint();
    const aside = { ...start, x: clampX(start.x + (Math.random() < 0.5 ? -9 : 9), start) };
    return [
      { ...aside, pose: "standing", speak: false },
      { ...start, pose: "looking", speak: true }
    ];
  }

  function circle() {
    const center = floorPoint();
    const steps = [0, 140, 260].map((deg) => {
      const rad = deg * Math.PI / 180;
      let x = clampX(center.x + Math.cos(rad) * 12, center);
      let y = center.level === "loft" ? center.y : clamp(center.y + Math.sin(rad) * 1.2, center.y - 1.2, 99);
      if (center.level !== "loft" && hitsSolid(x, y)) {
        x = center.x;
        y = center.y;
      }
      return {
        ...center,
        x,
        y,
        pose: "standing",
        speak: false
      };
    });
    return steps.concat([{ ...center, pose: "spinning", speak: true }]);
  }

  function pickBehavior() {
    const roll = Math.random();
    if (roll < 0.18) return stroll();
    if (roll < 0.30) return pace();
    if (roll < 0.40) return turnAbout();
    if (roll < 0.50) return hesitate();
    if (roll < 0.60) return [beatOf("sitting")];
    if (roll < 0.70) return [beatOf("sleeping")];
    if (roll < 0.78) return [beatOf("singing")];
    if (roll < 0.86) return [beatOf("spinning")];
    if (roll < 0.93) return circle();
    return [beatOf(null)];
  }

  function dwellFor(pose) {
    const range = DWELL[pose] || DWELL.standing;
    return range[0] + Math.random() * (range[1] - range[0]);
  }

  function waitForTap(token) {
    return new Promise((resolve) => {
      let settled = false;
      const finish = (ok) => {
        if (settled) return;
        settled = true;
        clearInterval(timer);
        if (advanceWait === finish) advanceWait = null;
        resolve(ok);
      };
      advanceWait = finish;
      const timer = setInterval(() => {
        if (token !== moveToken || held) finish(false);
      }, 80);
    });
  }

  async function playBeat(dest, token) {
    let arrived = true;
    for (const step of pathTo(dest)) {
      arrived = await walkTo(step, token);
      if (!arrived || token !== moveToken || held) return false;
    }
    state.pose = dest.pose || "standing";
    state.look = dest.look || null;
    pos.x = dest.x;
    pos.y = dest.y;
    pos.climb = endClimb(dest);
    renderActor();
    if (dest.face) setFace(dest.face);
    else if (dest.look) faceToward(dest.x, dest.look);
    applyPose();
    attention = { pose: state.pose, look: state.look };
    const gen = lineGen;
    const talks = dest.speak !== false && SPEAKS.has(state.pose);
    if (talks && script.autoSpeech !== false && dialogueMode !== "manual" && !silenced) {
      speakWatching(state.pose, state.look);
      return waitForTap(token);
    }
    if (dialogueMode === "manual") {
      await waitWhile(() => dialogueMode === "manual" && lineGen === gen && token === moveToken);
      return token === moveToken && !held;
    }
    const paused = await sleep(dest.speak === false ? 520 : dwellFor(state.pose), token);
    return paused && token === moveToken;
  }

  async function life() {
    await sleep(900, moveToken);
    while (true) {
      await waitWhile(() => held || !editor.hidden);
      const token = moveToken;
      const beats = pending ? [pending] : pickBehavior();
      pending = null;
      if (beats[0]) lastDest = beats[beats.length - 1];
      for (const dest of beats) {
        const ok = await playBeat(dest, token);
        if (!ok || token !== moveToken || held) break;
      }
      silenced = false;
    }
  }

  function showDialogue({ speaker, about, text, mode, topic }) {
    speakerEl.textContent = speaker || "";
    aboutEl.textContent = about ? `  ·  ${about}` : "";
    whoEl.hidden = !speaker && !about;
    lineEl.textContent = text || "……";
    tapHint.textContent = mode === "auto" || topic === "character" ? "タップで次へ" : "タップで閉じる";
    dialogueMode = mode;
    dialogueTopic = topic;
    dialogue.classList.add("open");
  }

  function hideDialogue() {
    dialogue.classList.remove("open");
    dialogueMode = null;
    dialogueTopic = null;
  }

  function closeDialogue() {
    if (!dialogue.classList.contains("open")) return;
    const wasAuto = dialogueMode === "auto";
    const wasManual = dialogueMode === "manual" && held;
    hideDialogue();
    if (wasAuto) {
      if (advanceWait) advanceWait(true);
      return;
    }
    if (!wasManual) return;
    const gen = holdGen;
    setTimeout(() => {
      if (held && gen === holdGen) held = false;
    }, 800);
  }

  function watchingLines(pose, look) {
    if (look && script.watching[look] && script.watching[look].length) return script.watching[look];
    if (script.watching[pose] && script.watching[pose].length) return script.watching[pose];
    return script.watching.looking || [];
  }

  function speakWatching(pose, look) {
    if (dialogueMode === "manual") return;
    const key = look ? `watch:${look}` : `watch:${pose}`;
    showDialogue({
      text: cycle(key, watchingLines(pose, look)),
      mode: "auto",
      topic: look || pose
    });
  }

  const pianoMusic = document.getElementById("piano-music");
  const nowPlaying = document.getElementById("now-playing");
  let pianoHeld = false;
  let pianoResumeAt = 0;

  pianoMusic.autoplay = false;
  pianoMusic.loop = false;
  pianoMusic.pause();
  try { pianoMusic.currentTime = 0; } catch (err) { /* not loaded yet */ }

  function playPiano() {
    if (pianoHeld) {
      nowPlaying.hidden = false;
      return;
    }
    pianoHeld = true;
    nowPlaying.hidden = false;
    try { pianoMusic.currentTime = 0; } catch (err) { /* starts at zero anyway */ }
    const started = pianoMusic.play();
    if (started && started.catch) {
      started.catch(() => {
        pianoHeld = false;
        nowPlaying.hidden = true;
      });
    }
  }

  pianoMusic.addEventListener("ended", () => {
    pianoHeld = false;
    nowPlaying.hidden = true;
  });

  pianoMusic.addEventListener("pause", () => {
    if (!pianoHeld || pianoMusic.ended) return;
    const duration = pianoMusic.duration;
    const time = pianoMusic.currentTime;
    if (!Number.isFinite(duration) || time < 0.3 || time > duration - 0.5) return;
    const now = performance.now();
    if (now - pianoResumeAt < 800) return;
    pianoResumeAt = now;
    const started = pianoMusic.play();
    if (started && started.catch) started.catch(() => {});
  });

  function openItem(id) {
    const item = script.items[id];
    if (!item) return;
    if (id === "piano") playPiano();
    if (dialogueMode === "manual" && dialogueTopic === id) {
      showDialogue({
        speaker: script.selfName,
        about: item.name,
        text: cycle(`item:${id}`, item.lines),
        mode: "manual",
        topic: id
      });
      return;
    }
    held = false;
    holdGen += 1;
    lineGen += 1;
    silenced = true;
    cutMovement();
    pending = room.approach[id] || { x: pos.x, y: pos.y, pose: "looking", look: id };
    showDialogue({
      speaker: script.selfName,
      about: item.name,
      text: cycle(`item:${id}`, item.lines),
      mode: "manual",
      topic: id
    });
  }

  function nextTouchPose() {
    const choices = TOUCH_POSES.filter((name) => name !== state.pose);
    return choices[Math.floor(Math.random() * choices.length)];
  }

  function openCharacter() {
    const pose = nextTouchPose();
    if (!(dialogueMode === "manual" && dialogueTopic === "character")) {
      if (!TOUCH_POSES.includes(state.pose)) attention = { pose: state.pose, look: state.look };
      held = true;
      holdGen += 1;
      lineGen += 1;
      silenced = true;
      cutMovement();
    }
    setFace(pose === "shy" ? -1 : 1);
    state.pose = pose;
    state.look = null;
    applyPose();
    showDialogue({
      text: cycle(`touch:${pose}`, script.touched[pose] || script.touched.standing),
      mode: "manual",
      topic: "character"
    });
  }

  function field(label, name, value, multiline) {
    const wrap = document.createElement("label");
    wrap.className = "field";
    const title = document.createElement("span");
    title.textContent = label;
    const input = document.createElement(multiline ? "textarea" : "input");
    input.name = name;
    if (multiline) input.value = value;
    else input.value = value;
    input.autocomplete = "off";
    input.autocapitalize = "off";
    input.spellcheck = false;
    wrap.append(title, input);
    return wrap;
  }

  function openEditor() {
    held = true;
    holdGen += 1;
    cutMovement();
    hideDialogue();
    statusEl.textContent = "";
    fields.replaceChildren();

    const check = document.createElement("label");
    check.className = "check";
    const box = document.createElement("input");
    box.type = "checkbox";
    box.name = "autoSpeech";
    box.checked = script.autoSpeech !== false;
    const checkText = document.createElement("span");
    checkText.textContent = "姿が動いているあいだも、独白を出す";
    check.append(box, checkText);
    fields.append(check);

    fields.append(field("ものを触れたときの名前", "selfName", script.selfName, false));

    const itemTitle = document.createElement("h2");
    itemTitle.textContent = "ものに触れたとき";
    fields.append(itemTitle);
    Object.keys(script.items).forEach((id) => {
      const item = script.items[id];
      fields.append(field(item.name, `item:${id}`, item.lines.join("\n"), true));
    });

    const watchTitle = document.createElement("h2");
    watchTitle.textContent = "姿を見ているとき";
    fields.append(watchTitle);
    const watchLabels = {
      sitting: "座っている",
      looking: "何かを見ている",
      sleeping: "寝ている",
      spinning: "回っている",
      singing: "歌っている",
      window: "窓を見ている",
      blossom: "桜を見ている",
      photos: "写真を見ている",
      chair: "椅子にいる",
      eye: "目を見ている",
      crystals: "結晶を見ている",
      hearth: "暖炉を見ている",
      tree: "白い木を見ている",
      piano: "ピアノのそばにいる",
      bottles: "瓶を見ている",
      sky: "天窓を見ている",
      bed: "ベッドを見ている",
      stairs: "階段を見ている",
      doors: "扉を見ている",
      clock: "時計を見ている",
      books: "本棚を見ている",
      sofa: "ソファにいる",
      flowers: "花を見ている",
      moon: "月を見ている",
      lamp: "ランプを見ている",
      counter: "カウンターを見ている",
      pendant: "灯りを見ている"
    };
    Object.keys(script.watching).forEach((id) => {
      fields.append(field(watchLabels[id] || id, `watch:${id}`, script.watching[id].join("\n"), true));
    });

    const touchTitle = document.createElement("h2");
    touchTitle.textContent = "姿に触れたとき";
    fields.append(touchTitle);
    const touchLabels = {
      walking: "歩いていた",
      sitting: "座っていた",
      standing: "立っていた",
      looking: "何かを見ていた",
      sleeping: "寝ていた",
      spinning: "回っていた",
      singing: "歌っていた",
      surprise: "びっくりした",
      question: "？",
      shy: "照れている",
      happy: "喜んでいる",
      pet: "撫でられている"
    };
    Object.keys(script.touched).forEach((id) => {
      fields.append(field(touchLabels[id] || id, `touch:${id}`, script.touched[id].join("\n"), true));
    });

    editor.hidden = false;
    fields.querySelector("input, textarea").focus();
  }

  function readEditor() {
    const next = clone(script);
    const box = fields.querySelector('input[name="autoSpeech"]');
    next.autoSpeech = Boolean(box && box.checked);
    next.selfName = fields.querySelector('input[name="selfName"]').value.trim() || next.selfName;
    fields.querySelectorAll("textarea").forEach((area) => {
      const [kind, id] = area.name.split(":");
      const lines = cleanLines(area.value.split("\n"));
      if (kind === "item" && next.items[id]) next.items[id].lines = lines;
      if (kind === "watch" && next.watching[id]) next.watching[id] = lines;
      if (kind === "touch" && next.touched[id]) next.touched[id] = lines;
    });
    return next;
  }

  function saveEditor() {
    script = readEditor();
    localStorage.setItem(KEY, JSON.stringify(serialize(script)));
    applyScriptLabels();
    closeEditor();
  }

  function closeEditor() {
    editor.hidden = true;
    held = false;
    silenced = false;
  }

  function exportScript() {
    const data = serialize(readEditor());
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = "inner-words.json";
    link.click();
    URL.revokeObjectURL(link.href);
    statusEl.textContent = "書き出しました。";
  }

  function resetScript() {
    const ok = window.confirm("書きかえたことばを消して、はじめのことばに戻します。");
    if (!ok) return;
    localStorage.removeItem(KEY);
    script = clone(window.STORY);
    applyScriptLabels();
    openEditor();
    statusEl.textContent = "はじめのことばに戻しました。保存してはじめるで部屋に戻ります。";
  }

  function importScript(event) {
    const file = event.target.files && event.target.files[0];
    event.target.value = "";
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const saved = JSON.parse(String(reader.result));
        const next = clone(window.STORY);
        applySaved(next, saved);
        script = next;
        localStorage.setItem(KEY, JSON.stringify(serialize(script)));
        applyScriptLabels();
        openEditor();
        statusEl.textContent = "読み込みました。";
      } catch (error) {
        statusEl.textContent = "このファイルは読み込めませんでした。";
      }
    };
    reader.readAsText(file);
  }
})();
