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
            label: "终极免死金牌",
            short: "60",
            cost: 500,
            feedback: "玄学护盾已展开，平时分拉满。",
            tone: "ultimate",
        },
    };

    const SLOT_COUNT = 6;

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
