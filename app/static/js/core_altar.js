(() => {
    const root = document.getElementById("coreAltar");
    if (!root) {
        return;
    }

    const categorySlug = root.dataset.categorySlug;
    const figureId = root.dataset.figureId;
    const founderName = (root.dataset.founderName || "先贤").trim();
    const ICON_URLS = {
        brain: root.dataset.iconBrain || "/static/assets/icon-brain.svg",
        floppy: root.dataset.iconFloppy || "/static/assets/icon-floppy.svg",
        amulet: root.dataset.iconAmulet || "/static/assets/icon-amulet.svg",
    };

    const sanityValue = document.getElementById("sanityValue");
    const sanityGaugeBar = document.getElementById("sanityGaugeBar");
    const sanityPanel = document.getElementById("sanityPanel");

    const knockBtn = document.getElementById("knockBtn");
    const deityImage = document.getElementById("deityImage");
    const deityDropZone = document.getElementById("deityDropZone");
    const floatLayer = document.getElementById("floatLayer");
    const inventoryZone = document.getElementById("inventoryZone");
    const blessingMsg = document.getElementById("blessingMsg");
    const fireworksLayer = document.getElementById("fireworksLayer");

    const buyButtons = document.querySelectorAll(".buy-btn");
    const floatDataNode = document.getElementById("floatLinesData");
    const floatPool = floatDataNode ? JSON.parse(floatDataNode.textContent || "[]") : [];

    const SHOP_ITEMS = {
        brain: {
            label: `${founderName}之脑`,
            short: "脑",
            cost: 50,
            feedback: "额外算力池已接入，局部过拟合成功。",
            tone: "ok",
        },
        floppy: {
            label: "量子速读软盘",
            short: "盘",
            cost: 100,
            feedback: "I/O 读写速度拉满，考点强制扫描中。",
            tone: "ok",
        },
        amulet: {
            label: "逢考必过牌",
            short: "PASS",
            cost: 200,
            feedback: "玄学护盾已展开，平时分拉满。",
            tone: "ultimate",
        },
    };

    const SLOT_COUNT = 3;

    const stateKey = `altar_state_${categorySlug}`;
    const defaultState = {
        sanity: 0,
        inventory: {
            brain: 0,
            floppy: 0,
            amulet: 0,
        },
    };

    function cloneDefaultState() {
        return JSON.parse(JSON.stringify(defaultState));
    }

    let audioCtx;

    function playTone({ freq = 160, duration = 0.06, gainValue = 0.03, type = "square" } = {}) {
        try {
            if (!audioCtx) {
                audioCtx = new (window.AudioContext || window.webkitAudioContext)();
            }
            const now = audioCtx.currentTime;
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            osc.type = type;
            osc.frequency.setValueAtTime(freq, now);
            gain.gain.setValueAtTime(gainValue, now);
            gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);
            osc.connect(gain);
            gain.connect(audioCtx.destination);
            osc.start(now);
            osc.stop(now + duration);
        } catch (_err) {
            // Audio is optional.
        }
    }

    function loadState() {
        try {
            const raw = localStorage.getItem(stateKey);
            if (!raw) {
                return cloneDefaultState();
            }
            const parsed = JSON.parse(raw);
            return {
                sanity: Number.parseInt(parsed.sanity, 10) || 0,
                inventory: {
                    brain: Number.parseInt(parsed.inventory?.brain, 10) || 0,
                    floppy: Number.parseInt(parsed.inventory?.floppy, 10) || 0,
                    amulet: Number.parseInt(parsed.inventory?.amulet, 10) || 0,
                },
            };
        } catch (_err) {
            return cloneDefaultState();
        }
    }

    const state = loadState();

    function saveState() {
        localStorage.setItem(stateKey, JSON.stringify(state));
    }

    function updateShopAvailability() {
        buyButtons.forEach((button) => {
            const itemId = button.dataset.item || "";
            const item = SHOP_ITEMS[itemId];
            if (!item) {
                return;
            }
            const affordable = state.sanity >= item.cost;
            button.disabled = !affordable;
            button.classList.toggle("affordable", affordable);
            button.classList.toggle("insufficient", !affordable);
        });
    }

    function updateSanity() {
        if (sanityValue) {
            sanityValue.textContent = String(state.sanity);
        }

        const gaugePercent = Math.max(0, Math.min(100, Math.round((state.sanity / 500) * 100)));
        if (sanityGaugeBar) {
            sanityGaugeBar.style.width = `${gaugePercent}%`;
        }

        if (sanityPanel) {
            sanityPanel.classList.toggle("low", state.sanity < 40);
        }

        root.classList.toggle("low-sanity", state.sanity < 40);
        updateShopAvailability();
    }

    function renderInventory() {
        if (!inventoryZone) {
            return;
        }

        inventoryZone.innerHTML = "";

        const occupied = Object.entries(state.inventory)
            .filter(([, count]) => count > 0)
            .map(([itemId, count]) => ({ itemId, count }));

        for (let i = 0; i < SLOT_COUNT; i += 1) {
            const slot = document.createElement("div");
            slot.className = "inv-slot";

            const item = occupied[i];
            if (!item) {
                slot.innerHTML = "<span class='slot-placeholder'>▢</span>";
                inventoryZone.appendChild(slot);
                continue;
            }

            const meta = SHOP_ITEMS[item.itemId];
            const chip = document.createElement("div");
            chip.className = "inv-chip";
            chip.draggable = true;
            chip.dataset.item = item.itemId;
            chip.title = meta.label;
            chip.innerHTML = `
                <span class="inv-art inv-art-${item.itemId}" aria-hidden="true">
                    <img src="${ICON_URLS[item.itemId]}" alt="">
                </span>
                <strong>x${item.count}</strong>
            `;

            slot.appendChild(chip);
            inventoryZone.appendChild(slot);
        }
    }

    function getShopCard(itemId) {
        const button = document.querySelector(`.buy-btn[data-item="${itemId}"]`);
        if (!(button instanceof HTMLElement)) {
            return null;
        }
        const card = button.closest(".shop-item");
        return card instanceof HTMLElement ? card : null;
    }

    function rectCenter(rect) {
        return {
            x: rect.left + rect.width / 2,
            y: rect.top + rect.height / 2,
        };
    }

    function getPurchaseSource(itemId) {
        const shopCard = getShopCard(itemId);
        const shopRect = shopCard?.getBoundingClientRect() || null;

        if (itemId === "brain" && deityImage) {
            const deityRect = deityImage.getBoundingClientRect();
            if (deityRect.width > 0 && deityRect.height > 0) {
                return {
                    x: deityRect.left + deityRect.width * 0.5,
                    y: deityRect.top + deityRect.height * 0.24,
                    shopCard,
                };
            }
        }

        if (shopRect) {
            const center = rectCenter(shopRect);
            return {
                x: center.x,
                y: center.y,
                shopCard,
            };
        }

        return null;
    }

    function getInventoryTarget(itemId) {
        if (!inventoryZone) {
            return null;
        }
        const chip = inventoryZone.querySelector(`.inv-chip[data-item="${itemId}"]`);
        if (!(chip instanceof HTMLElement)) {
            return null;
        }

        const slot = chip.closest(".inv-slot");
        if (!(slot instanceof HTMLElement)) {
            return null;
        }

        const center = rectCenter(slot.getBoundingClientRect());
        return {
            slot,
            x: center.x,
            y: center.y,
        };
    }

    function flashSanitySpend() {
        if (!sanityPanel) {
            return;
        }
        sanityPanel.classList.remove("spend-flash");
        void sanityPanel.offsetWidth;
        sanityPanel.classList.add("spend-flash");
        setTimeout(() => sanityPanel.classList.remove("spend-flash"), 260);
    }

    function triggerSlotImpact(slot, itemId) {
        slot.classList.remove("slot-impact", "slot-impact-brain", "slot-impact-floppy", "slot-impact-amulet");
        void slot.offsetWidth;
        slot.classList.add("slot-impact", `slot-impact-${itemId}`);
        setTimeout(() => {
            slot.classList.remove("slot-impact", "slot-impact-brain", "slot-impact-floppy", "slot-impact-amulet");
        }, 420);
    }

    function triggerShopCardFx(itemId, fxClass) {
        const card = getShopCard(itemId);
        if (!card) {
            return;
        }
        card.classList.remove(fxClass);
        void card.offsetWidth;
        card.classList.add(fxClass);
        setTimeout(() => card.classList.remove(fxClass), 420);
    }

    function createFlyingNode(extraClass) {
        const node = document.createElement("div");
        node.className = `loot-fx-node ${extraClass}`;
        document.body.appendChild(node);
        return node;
    }

    function randomBinaryChunk(length) {
        let out = "";
        for (let i = 0; i < length; i += 1) {
            out += Math.random() > 0.5 ? "1" : "0";
            if (i % 4 === 3 && i !== length - 1) {
                out += " ";
            }
        }
        return out;
    }

    function spawnBinaryBarrage() {
        const layer = document.createElement("div");
        layer.className = "barrage-layer binary-barrage";

        const count = Math.max(120, Math.min(190, Math.floor(window.innerHeight / 4)));
        for (let i = 0; i < count; i += 1) {
            const line = document.createElement("span");
            line.className = "binary-line";
            line.textContent = randomBinaryChunk(18 + Math.floor(Math.random() * 26));
            line.style.setProperty("--top", `${Math.random() * 100}%`);
            line.style.setProperty("--left-start", `${104 + Math.random() * 18}vw`);
            line.style.setProperty("--dur", `${1.9 + Math.random() * 1.2}s`);
            line.style.setProperty("--delay", `${Math.random() * 0.4}s`);
            line.style.setProperty("--size", `${0.8 + Math.random() * 0.38}rem`);
            line.style.setProperty("--hue", `${168 + Math.random() * 48}`);
            layer.appendChild(line);
        }

        document.body.appendChild(layer);
        root.classList.remove("intrusion-on");
        void root.offsetWidth;
        root.classList.add("intrusion-on");

        setTimeout(() => root.classList.remove("intrusion-on"), 900);
        setTimeout(() => layer.remove(), 3000);
    }

    function spawnPassBarrage() {
        const layer = document.createElement("div");
        layer.className = "barrage-layer pass-barrage";

        const count = 110;
        for (let i = 0; i < count; i += 1) {
            const tag = document.createElement("span");
            tag.className = "pass-tag";
            tag.textContent = i % 3 === 0 ? "[ PASS ]" : "PASS";
            tag.style.setProperty("--left", `${Math.random() * 100}%`);
            tag.style.setProperty("--top", `${Math.random() * 100}%`);
            tag.style.setProperty("--dur", `${1.2 + Math.random() * 1.05}s`);
            tag.style.setProperty("--delay", `${Math.random() * 0.34}s`);
            tag.style.setProperty("--rot", `${-14 + Math.random() * 28}deg`);
            tag.style.setProperty("--size", `${0.86 + Math.random() * 0.7}rem`);
            layer.appendChild(tag);
        }

        document.body.appendChild(layer);
        root.classList.remove("pass-rain-on");
        void root.offsetWidth;
        root.classList.add("pass-rain-on");

        setTimeout(() => root.classList.remove("pass-rain-on"), 980);
        setTimeout(() => layer.remove(), 2400);
    }

    function spawnBrainBarrage() {
        const layer = document.createElement("div");
        layer.className = "barrage-layer brain-barrage";

        const count = 84;
        for (let i = 0; i < count; i += 1) {
            const tag = document.createElement("span");
            tag.className = "brain-tag";
            tag.textContent = "已自动长到你的大脑";
            tag.style.setProperty("--left", `${Math.random() * 100}%`);
            tag.style.setProperty("--top", `${Math.random() * 100}%`);
            tag.style.setProperty("--dur", `${1.45 + Math.random() * 1.05}s`);
            tag.style.setProperty("--delay", `${Math.random() * 0.34}s`);
            tag.style.setProperty("--rot", `${-11 + Math.random() * 22}deg`);
            tag.style.setProperty("--size", `${1 + Math.random() * 0.72}rem`);
            layer.appendChild(tag);
        }

        document.body.appendChild(layer);
        root.classList.remove("brain-rain-on");
        void root.offsetWidth;
        root.classList.add("brain-rain-on");

        setTimeout(() => root.classList.remove("brain-rain-on"), 980);
        setTimeout(() => layer.remove(), 2400);
    }

    function pointFrame(point, scale = 1) {
        return `translate3d(${point.x}px, ${point.y}px, 0) translate(-50%, -50%) scale(${scale})`;
    }

    function animateNode(node, keyframes, options) {
        if (typeof node.animate === "function") {
            return node
                .animate(keyframes, options)
                .finished.catch(() => undefined);
        }
        const last = keyframes[keyframes.length - 1];
        if (last?.transform) {
            node.style.transform = last.transform;
        }
        return new Promise((resolve) => {
            setTimeout(resolve, options?.duration || 300);
        });
    }

    function triggerBrainExtractionFx() {
        triggerGlitch();
        if (!deityDropZone) {
            return;
        }
        deityDropZone.classList.remove("extracting");
        void deityDropZone.offsetWidth;
        deityDropZone.classList.add("extracting");
        setTimeout(() => deityDropZone.classList.remove("extracting"), 260);
    }

    function animateBrainPurchase(source, target) {
        const node = createFlyingNode("loot-brain-fly");
        node.innerHTML = `<img src="${ICON_URLS.brain}" alt="">`;

        const arcHeight = Math.max(140, Math.abs(target.x - source.x) * 0.24);
        const mid = {
            x: (source.x + target.x) / 2 + (target.x > source.x ? -52 : 52),
            y: Math.min(source.y, target.y) - arcHeight,
        };

        triggerBrainExtractionFx();
        spawnBrainBarrage();
        playTone({ freq: 410, duration: 0.06, gainValue: 0.032, type: "sawtooth" });

        animateNode(
            node,
            [
                { transform: pointFrame(source, 0.48), opacity: 0 },
                { transform: pointFrame(mid, 1.18), opacity: 1, offset: 0.44 },
                { transform: pointFrame(target, 0.72), opacity: 0.95 },
            ],
            { duration: 1080, easing: "cubic-bezier(0.18, 0.72, 0.12, 1)" }
        ).then(() => {
            node.remove();
            triggerSlotImpact(target.slot, "brain");
            playTone({ freq: 288, duration: 0.07, gainValue: 0.03, type: "triangle" });
        });
    }

    function animateFloppyPurchase(source, target) {
        const node = createFlyingNode("loot-floppy-fly");
        for (let i = 0; i < 13; i += 1) {
            const strip = document.createElement("span");
            strip.className = "data-strip";
            strip.style.setProperty("--delay", `${i * 0.014}s`);
            strip.style.top = `${6 + i * 3}px`;
            node.appendChild(strip);
        }

        triggerShopCardFx("floppy", "scan-pulse");
        spawnBinaryBarrage();
        playTone({ freq: 360, duration: 0.04, gainValue: 0.028, type: "square" });

        const mid = {
            x: source.x + (target.x - source.x) * 0.72,
            y: source.y,
        };

        animateNode(
            node,
            [
                { transform: pointFrame(source, 0.58), opacity: 0 },
                { transform: pointFrame(mid, 1), opacity: 1, offset: 0.58 },
                { transform: pointFrame(target, 0.74), opacity: 0.95 },
            ],
            { duration: 860, easing: "linear" }
        ).then(() => {
            node.remove();
            triggerSlotImpact(target.slot, "floppy");
            playTone({ freq: 540, duration: 0.05, gainValue: 0.03, type: "square" });
            setTimeout(() => {
                playTone({ freq: 620, duration: 0.04, gainValue: 0.024, type: "triangle" });
            }, 85);
        });
    }

    function animateAmuletPurchase(source, target) {
        const node = createFlyingNode("loot-chip-fly");
        node.innerHTML = "<span class='chip-pass'>PASS</span>";

        triggerShopCardFx("amulet", "flip-pass");
        spawnPassBarrage();
        playTone({ freq: 330, duration: 0.05, gainValue: 0.03, type: "sawtooth" });

        animateNode(
            node,
            [
                { transform: pointFrame(source, 0.68), opacity: 0.1 },
                { transform: pointFrame(target, 1), opacity: 1 },
            ],
            { duration: 420, easing: "cubic-bezier(0.18, 0.84, 0.24, 1)" }
        ).then(() => {
            node.remove();
            triggerSlotImpact(target.slot, "amulet");
            triggerShake();
            playTone({ freq: 96, duration: 0.09, gainValue: 0.045, type: "square" });
        });
    }

    function runPurchaseAnimation(itemId, source) {
        if (!source) {
            return;
        }
        flashSanitySpend();

        requestAnimationFrame(() => {
            const target = getInventoryTarget(itemId);
            if (!target) {
                return;
            }

            if (itemId === "brain") {
                animateBrainPurchase(source, target);
                return;
            }
            if (itemId === "floppy") {
                animateFloppyPurchase(source, target);
                return;
            }
            if (itemId === "amulet") {
                animateAmuletPurchase(source, target);
            }
        });
    }

    function flashStatus(text, tone = "ok") {
        if (!blessingMsg) {
            return;
        }
        blessingMsg.textContent = text;
        blessingMsg.classList.remove("ok", "warn", "ultimate");
        blessingMsg.classList.add(tone);
    }

    function triggerGlitch() {
        root.classList.remove("glitch");
        void root.offsetWidth;
        root.classList.add("glitch");
        setTimeout(() => root.classList.remove("glitch"), 190);
    }

    function triggerShake() {
        root.classList.remove("screen-shake");
        void root.offsetWidth;
        root.classList.add("screen-shake");
        setTimeout(() => root.classList.remove("screen-shake"), 180);
    }

    function triggerDeityFlash() {
        if (!deityImage) {
            return;
        }
        deityImage.classList.remove("deity-flash");
        void deityImage.offsetWidth;
        deityImage.classList.add("deity-flash");
        setTimeout(() => deityImage.classList.remove("deity-flash"), 220);
    }

    function spawnFloatText() {
        if (!floatLayer) {
            return;
        }

        const text = floatPool.length
            ? floatPool[Math.floor(Math.random() * floatPool.length)]
            : "算力 +1";

        const node = document.createElement("div");
        node.className = "float-text";
        node.textContent = text;
        node.style.left = `${20 + Math.random() * 60}%`;
        node.style.top = `${58 + Math.random() * 15}%`;

        floatLayer.appendChild(node);
        requestAnimationFrame(() => node.classList.add("show"));

        setTimeout(() => {
            node.remove();
        }, 1200);
    }

    function spawnButtonRipple() {
        if (!knockBtn) {
            return;
        }
        const ripple = document.createElement("span");
        ripple.className = "knock-ripple";
        knockBtn.appendChild(ripple);

        requestAnimationFrame(() => {
            ripple.classList.add("show");
        });

        setTimeout(() => {
            ripple.remove();
        }, 450);
    }

    function knock() {
        state.sanity += 1;
        saveState();
        updateSanity();

        triggerShake();
        triggerDeityFlash();
        spawnFloatText();
        spawnButtonRipple();

        knockBtn?.classList.add("pressed");
        setTimeout(() => knockBtn?.classList.remove("pressed"), 120);

        playTone({ freq: 215, duration: 0.05, gainValue: 0.035, type: "triangle" });
    }

    function buyItem(itemId) {
        const item = SHOP_ITEMS[itemId];
        if (!item) {
            return;
        }

        const purchaseSource = getPurchaseSource(itemId);

        if (state.sanity < item.cost) {
            flashStatus("理智值不足，继续敲木鱼。", "warn");
            playTone({ freq: 72, duration: 0.08, gainValue: 0.03, type: "square" });
            triggerGlitch();
            return;
        }

        state.sanity -= item.cost;
        state.inventory[itemId] += 1;

        saveState();
        updateSanity();
        renderInventory();

        flashStatus(`${item.label} 已入库。拖拽到神像完成献祭。`, "ok");
        playTone({ freq: 300, duration: 0.07, gainValue: 0.03, type: "sawtooth" });
        runPurchaseAnimation(itemId, purchaseSource);
    }

    function spawnUltimateFireworks() {
        if (!fireworksLayer) {
            return;
        }

        fireworksLayer.innerHTML = "";
        for (let i = 0; i < 44; i += 1) {
            const pixel = document.createElement("span");
            pixel.className = "fire-pixel";
            pixel.style.left = `${5 + Math.random() * 90}%`;
            pixel.style.top = `${8 + Math.random() * 68}%`;
            pixel.style.animationDelay = `${Math.random() * 0.25}s`;
            fireworksLayer.appendChild(pixel);
        }
        fireworksLayer.classList.add("show");

        setTimeout(() => {
            fireworksLayer.classList.remove("show");
            fireworksLayer.innerHTML = "";
        }, 900);
    }

    function syncBrainOffer() {
        fetch(`/api/figures/${figureId}/brain`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
        }).catch(() => {
            // Keep altar flow responsive even if API sync fails.
        });
    }

    function sacrifice(itemId) {
        const item = SHOP_ITEMS[itemId];
        if (!item) {
            return;
        }

        triggerDeityFlash();
        playTone({ freq: 345, duration: 0.07, gainValue: 0.04, type: "triangle" });

        if (itemId === "brain") {
            syncBrainOffer();
        }

        if (itemId === "amulet") {
            spawnUltimateFireworks();
            flashStatus(item.feedback, "ultimate");
            return;
        }

        flashStatus(item.feedback, item.tone);
    }

    function consumeInventoryItem(itemId) {
        if (!state.inventory[itemId]) {
            return;
        }

        state.inventory[itemId] -= 1;
        saveState();
        updateSanity();
        renderInventory();
        sacrifice(itemId);
    }

    function setupDragAndDrop() {
        if (!inventoryZone || !deityDropZone) {
            return;
        }

        inventoryZone.addEventListener("dragstart", (event) => {
            const target = event.target;
            if (!(target instanceof Element)) {
                return;
            }
            const chip = target.closest(".inv-chip");
            if (!(chip instanceof HTMLElement)) {
                return;
            }
            event.dataTransfer?.setData("text/plain", chip.dataset.item || "");
            event.dataTransfer?.setDragImage(chip, 10, 10);
        });

        deityDropZone.addEventListener("dragover", (event) => {
            event.preventDefault();
            deityDropZone.classList.add("drag-over");
        });

        deityDropZone.addEventListener("dragleave", () => {
            deityDropZone.classList.remove("drag-over");
        });

        deityDropZone.addEventListener("drop", (event) => {
            event.preventDefault();
            deityDropZone.classList.remove("drag-over");
            const itemId = event.dataTransfer?.getData("text/plain") || "";
            consumeInventoryItem(itemId);
        });
    }

    if (knockBtn) {
        knockBtn.addEventListener("click", knock);
    }

    window.addEventListener("keydown", (event) => {
        if (event.code === "Space" && !event.repeat) {
            event.preventDefault();
            knock();
        }
    });

    buyButtons.forEach((button) => {
        button.addEventListener("click", () => {
            buyItem(button.dataset.item || "");
        });
    });

    setupDragAndDrop();
    updateSanity();
    renderInventory();
    flashStatus("敲木鱼积攒理智值，购买祭品并拖拽献祭。", "ok");
})();
